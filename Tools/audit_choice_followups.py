# -*- coding: utf-8 -*-
"""列出每个 menu 的选项、分支内写入的变量，以及这些变量在别处被读取的次数。

用法: python -B Tools/audit_choice_followups.py <项目根目录> [输出.json]
只读审计工具: 找出"选完之后没有任何后续读取"的选择, 供补后果时排优先级。
"""
import re, sys, io, json, glob, os, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
ROOT = sys.argv[1]
files = sorted(glob.glob(os.path.join(ROOT, "game", "*.rpy")))
SKIP = ("test_game", "test_", "screens", "gui", "options", "changelog")
src = {}
for f in files:
    name = os.path.basename(f)
    if name.startswith(SKIP): continue
    src[name] = open(f, encoding="utf-8").read().split("\n")
alltext = {n: "\n".join(l) for n, l in src.items()}
ASSIGN = re.compile(r"^\s*\$\s*([A-Za-z_]\w*)\s*(?:=(?!=)|\+=|-=)")
APPEND = re.compile(r"^\s*\$\s*([A-Za-z_]\w*)\.(?:append|add)\(")
def indent(l): return len(l) - len(l.lstrip(" "))
read_cache = {}
def reads(var):
    if var in read_cache: return read_cache[var]
    pat = re.compile(r"(?<![\w.])" + re.escape(var) + r"(?!\w)")
    n = 0
    for name, lines in src.items():
        for l in lines:
            s = l.strip()
            if not pat.search(s): continue
            if re.match(r"^\$\s*" + re.escape(var) + r"\s*(=(?!=)|\+=|-=)", s): continue
            if s.startswith(("default ", "define ", "#")): continue
            if re.match(r'^"' + re.escape(var) + r'"\s*:', s): continue
            n += 1
    read_cache[var] = n
    return n
menus = []
for name, lines in src.items():
    label = ""
    i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^label\s+(\w+)", l)
        if m: label = m.group(1)
        if l.strip() == "menu:":
            mi = indent(l); important = False
            for k in range(max(0, i - 4), i):
                if "mark_important_choice" in lines[k]: important = True
            opts = []; j = i + 1; cur = None
            while j < len(lines):
                lj = lines[j]
                if lj.strip() and indent(lj) <= mi: break
                om = re.match(r'^\s*"(.+?)"(?:\s+if\s+(.+?))?\s*:\s*$', lj)
                if om and indent(lj) == mi + 4:
                    cur = {"text": om.group(1), "cond": om.group(2), "vars": [], "jump": None, "logged": False, "stat": 0, "lines": 0}
                    opts.append(cur)
                elif cur is not None and lj.strip():
                    cur["lines"] += 1
                    a = ASSIGN.match(lj) or APPEND.match(lj)
                    if a and not a.group(1).startswith("_"): cur["vars"].append(a.group(1))
                    if "log_decision" in lj: cur["logged"] = True
                    if re.search(r"change_(stat|rel|prosperity)", lj): cur["stat"] += 1
                    jm = re.match(r"^\s*(?:jump|call)\s+(\w+)", lj)
                    if jm and cur["jump"] is None: cur["jump"] = jm.group(1)
                j += 1
            if len(opts) >= 2:
                menus.append({"file": name, "line": i + 1, "label": label, "important": important, "opts": opts})
            i = j; continue
        i += 1
# 跳转目标 label 内写入的变量也算（常见 jump xxx 分支）
label_pos = {}
for name, lines in src.items():
    for idx, l in enumerate(lines):
        m = re.match(r"^label\s+(\w+)", l)
        if m: label_pos[m.group(1)] = (name, idx)
def label_vars(lab, limit=400):
    if lab not in label_pos: return []
    name, idx = label_pos[lab]; out = []
    for l in src[name][idx + 1: idx + 1 + limit]:
        if re.match(r"^label\s+\w+", l): break
        a = ASSIGN.match(l) or APPEND.match(l)
        if a and not a.group(1).startswith("_"): out.append(a.group(1))
    return out
GENERIC = {"governance_events_seen", "quick_menu", "renpy", "persistent"}
rows = []
for m in menus:
    distinct = set(o["jump"] for o in m["opts"] if o["jump"])
    per = []
    for o in m["opts"]:
        vs = set(o["vars"]) | (set(label_vars(o["jump"])) if o["jump"] else set())
        vs -= GENERIC
        r = {v: reads(v) for v in vs}
        per.append({"text": o["text"][:40], "live": {v: n for v, n in r.items() if n > 0}, "dead": [v for v, n in r.items() if n == 0], "stat": o["stat"], "logged": o["logged"], "jump": o["jump"], "lines": o["lines"]})
    live_total = sum(len(p["live"]) for p in per)
    rows.append({**{k: m[k] for k in ("file", "line", "label", "important")}, "n_opts": len(per), "live_total": live_total, "logged": any(p["logged"] for p in per), "distinct_jumps": len(distinct), "opts": per})
if len(sys.argv) > 2:
    json.dump(rows, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("menus:", len(rows))
flagged = [r for r in rows if r["live_total"] == 0]
print("menus where no option sets any variable read elsewhere:", len(flagged))
byf = collections.Counter(r["file"] for r in flagged); tot = collections.Counter(r["file"] for r in rows)
for f in sorted(tot, key=lambda x: -tot[x])[:22]: print(f"  {f:34s} menus {tot[f]:3d}  no-followup {byf.get(f,0):3d}")
imp = [r for r in flagged if r["important"] or r["logged"]]
print("of those, marked important or logged as a decision:", len(imp))
