# -*- coding: utf-8 -*-
"""导出送审用的全量游戏文本（TapTap 文本送审要求：游戏内出现的每句话都能在文本里搜到）。

范围：会打进包的 game/*.rpy（不含 test_*/_tmp_*）里所有含中文的字符串字面量，
包括对白、旁白、选项、界面文字、提示、日志和 Python 数据表里的文案。
不含：注释、函数文档字符串、图片里画死的文字、配音。

用法: python -B Tools/export_review_text.py <输出目录>
产出: 游戏文本.xlsx（文件/行号/类型/说话人/文本/原始写法）与 游戏文本.txt（纯文本，便于搜索）。
"""
from __future__ import annotations

import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
CJK = re.compile(r"[㐀-鿿]")
TAG = re.compile(r"\{/?[a-zA-Z_#=][^{}]*\}|\{/?[a-zA-Z]\}")
ILLEGAL_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def shipped_scripts() -> list[str]:
    out = subprocess.run(["git", "ls-files", "game/*.rpy"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
    return sorted(p for p in out.splitlines() if not Path(p).name.startswith(("test_", "_tmp_")))


def string_literals(text: str):
    """Yield (line_number, raw_body, is_triple, code_before_on_line) for every string literal outside comments."""
    i, n, line = 0, len(text), 1
    line_start = 0
    while i < n:
        ch = text[i]
        if ch == "\n":
            line += 1
            line_start = i + 1
            i += 1
        elif ch == "#":
            while i < n and text[i] != "\n":
                i += 1
        elif ch in "\"'`":
            triple = text.startswith(ch * 3, i) and ch != "`"
            quote = ch * 3 if triple else ch
            start_line, before = line, text[line_start:i]
            j = i + len(quote)
            body = []
            while j < n:
                if text[j] == "\\" and j + 1 < n:
                    body.append(text[j:j + 2])
                    if text[j + 1] == "\n":
                        line += 1
                        line_start = j + 2
                    j += 2
                    continue
                if text.startswith(quote, j):
                    break
                if text[j] == "\n":
                    if not triple:
                        break  # 未闭合的单行引号（如注释外的撇号），放弃
                    line += 1
                    line_start = j + 1
                body.append(text[j])
                j += 1
            else:
                break
            if text.startswith(quote, j):
                yield start_line, "".join(body), triple, before
                i = j + len(quote)
            else:
                i += 1
        else:
            i += 1


def clean(raw: str) -> str:
    s = raw.replace("\\\n", "")
    s = s.replace('\\"', '"').replace("\\'", "'").replace("\\n", "\n").replace("\\\\", "\\")
    s = s.replace("{{", "\x01").replace("[[", "[")
    s = TAG.sub("", s).replace("\x01", "{")
    s = s.replace("%%", "%")
    return ILLEGAL_XML.sub("", s).strip()


def character_names() -> dict[str, str]:
    names = {}
    pattern = re.compile(r'^\s*define\s+(\w+)\s*=\s*(?:Dynamic)?Character\(\s*_?\(?\s*"([^"]*)"', re.M)
    for rel in shipped_scripts():
        for var, name in pattern.findall((ROOT / rel).read_text(encoding="utf-8")):
            names.setdefault(var, name)
    return names


def classify(before: str, after: str, names: dict[str, str]) -> tuple[str, str]:
    stripped = before.strip()
    if stripped == "":
        if after.lstrip().startswith(":") or re.match(r"\s*(if .*)?:\s*$", after):
            return "选项", ""
        return "旁白", ""
    match = re.fullmatch(r"(\w+)(?:\s+\w+)*", stripped)
    if match and match.group(1) in names:
        return "对白", names[match.group(1)] or match.group(1)
    return "界面与其他", ""


def collect() -> list[tuple[str, int, str, str, str, str]]:
    names = character_names()
    rows = []
    for rel in shipped_scripts():
        text = (ROOT / rel).read_text(encoding="utf-8").replace("\r\n", "\n")
        lines = text.split("\n")
        for line_no, raw, triple, before in string_literals(text):
            if not CJK.search(raw):
                continue
            if triple and before.strip() == "":
                previous = next((l for l in reversed(lines[:line_no - 1]) if l.strip()), "")
                if re.match(r"\s*(def|class)\b.*:\s*(#.*)?$", previous):
                    continue  # 函数文档字符串，不会显示
            source_line = lines[line_no - 1] if line_no - 1 < len(lines) else ""
            after = source_line[len(before) + len(raw) + (6 if triple else 2):]
            kind, speaker = classify(before, after, names)
            cleaned = clean(raw)
            if cleaned:
                rows.append((rel[len("game/"):], line_no, kind, speaker, cleaned, raw))
    return rows


def column(index: int) -> str:
    return "ABCDEFGHIJ"[index]


def write_xlsx(path: Path, header: tuple[str, ...], rows) -> None:
    def cell(ref: str, value) -> str:
        if isinstance(value, int):
            return f'<c r="{ref}"><v>{value}</v></c>'
        return f'<c r="{ref}" t="inlineStr"><is><t xml:space="preserve">{escape(ILLEGAL_XML.sub("", str(value)))}</t></is></c>'

    sheet = io.StringIO()
    sheet.write('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                '<cols><col min="1" max="1" width="28" customWidth="1"/><col min="2" max="2" width="8" customWidth="1"/>'
                '<col min="3" max="4" width="14" customWidth="1"/><col min="5" max="6" width="90" customWidth="1"/></cols><sheetData>')
    for r, row in enumerate([header] + list(rows), 1):
        sheet.write(f'<row r="{r}">' + "".join(cell(f"{column(c)}{r}", v) for c, v in enumerate(row)) + "</row>")
    sheet.write("</sheetData></worksheet>")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="xml" ContentType="application/xml"/>'
                   '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                   '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                   '</Types>')
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
                   '</Relationships>')
        z.writestr("xl/workbook.xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                   'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                   '<sheets><sheet name="游戏文本" sheetId="1" r:id="rId1"/></sheets></workbook>')
        z.writestr("xl/_rels/workbook.xml.rels",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
                   '</Relationships>')
        z.writestr("xl/worksheets/sheet1.xml", sheet.getvalue())


def main() -> int:
    if hasattr(sys.stdout, "buffer"):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    rows = collect()
    write_xlsx(out / "游戏文本.xlsx", ("文件", "行号", "类型", "说话人", "文本", "脚本原始写法"), rows)
    with (out / "游戏文本.txt").open("w", encoding="utf-8-sig", newline="\r\n") as f:
        current = None
        for rel, line_no, kind, speaker, cleaned, _ in rows:
            if rel != current:
                f.write(f"\n==== {rel} ====\n")
                current = rel
            prefix = f"{speaker}：" if speaker else ("【选项】" if kind == "选项" else "")
            f.write(prefix + cleaned + "\n")
    total = sum(len(re.sub(r"\s", "", r[4])) for r in rows)
    chinese = sum(len(CJK.findall(r[4])) for r in rows)
    kinds = {}
    for r in rows:
        kinds[r[2]] = kinds.get(r[2], 0) + 1
    print(f"scripts: {len(shipped_scripts())}; entries: {len(rows)}; by kind: {kinds}")
    print(f"characters (no whitespace): {total}; Chinese characters: {chinese}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
