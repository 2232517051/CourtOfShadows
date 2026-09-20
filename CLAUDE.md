# CourtOfShadows — 开发规范

## 写新剧情前必读（强制）

任何写新章节、改对话、加旁白或设计选项前，依次读取：

1. CANON.md——人物、时空、物品和跨作品事实。
2. 当前场景的连续上下文、分支变量、物理状态和人物知情范围。
3. docs/writing-style/INDEX.md——只按索引读取最多三个活动正例。
4. docs/writing-style/guidance.md——只读取已经由用户逐条批准的活动指导。

检索顺序固定为：同角色 > 同 scene_type > 同 text_mode > 较新的
approved_on。没有合适正例时，直接依据 canon 与连续场景上下文，使用
Opus 4.6 生成文案，检查事实、连贯性与人物知情范围后接入正式 .rpy。
用户于 2026-09-11 取消三稿盲选及选稿后才能接入的门禁；文风库为空或处于
萌芽期不阻止正常开发。指定模型不可用时说明限制，不静默替换模型。

仅在用户明确要求开展文风库验证时，十二份 full 正例覆盖六类场景各两次后，
陌生场景成熟盲测每轮只让
一稿读取正例，另外两稿不得读取正例。三稿共用同一事实卡并随机打乱，
不得向用户泄露文风库稿的位置。validation-log.md 只按时间顺序追加用户
选择后的元数据，不保存候选原文；混稿未指定主要底稿或三稿全拒的轮次
不计成绩。

拟将文本收录进正例库时，必须展示完整清稿并单独询问是否收录。只有明确
确认才允许写入 approved/；局部确认记为 fragment。fragment 只保存用户
明确圈定的原句，不得补衔接句或推断上下文；废稿不落盘。失败
原因只记录用户确认的内容，单条最多二百字。用户原话超过上限时，不得
直接截断；先提出忠实压缩版，再经用户单独确认后记录。

用户撤回正例时，在同一提交中删除正例文件及 INDEX 对应行并重算阶段；
不把撤回文本转存为反例，恢复能力只交给 Git 历史。

成形期出现可复用的共同特征时，先展示一条干净表述并单独询问“是否收录
为 COS-Gxxx？”。只有与正例相同的明确答复才可追加到 guidance.md；模型
自行归纳的文风总结不得进入活动指导。

玩家指出新的 canon 错误时，继续按 CANON.md 末尾格式追加事实记录。
玩家指出新的文风问题时，只有用户确认后的失败原因才能进入
failure-reasons.md，不再实行文风清单“只增不减”。

写完后继续运行：

    python -B Tools/scan_canon.py

修改文风库文件时另运行：

    python -B Tools/validate_writing_style.py --root .

历史启发式扫描器可以按需运行，但不作为文风通过门槛。文案事实由
CANON.md 裁决；扫描器不能代替文案审查。正例库收录审批和可选的文风库
盲测不作为正常游戏文案接入的前置条件。

## 立绘 show 指令规范（强制）

每新增一处 `show XXX_img at left` 都必须**同时完成**：

1. **前面紧跟 `$ hide_all_chars("XXX_img")`** — 防叠加。
   唯一例外：前一行已是 `scene bg ...`（scene 会清所有立绘）。
2. **CHAR_IMG_TAGS 里有 `XXX_img`**（`game/char_helpers.rpy`）— 否则 `hide_all_chars` 遍历不到，清不掉它。
3. **Character 的 image 参数与 img tag 对齐**（`game/characters.rpy`）— `Character(..., image="XXX")` 必须让 `XXX_img` 存在于 `images_def.rpy`，且该角色所有台词位置都是 show 的同一个 tag。不要让 Character 期望 tag A，代码 show tag B。

双人同屏例外：`show ... at right` 不加 `hide_all_chars`（全项目 121 处 at right，其中 14 处是 A+B 同屏对话，callback 方案会毁它们）。详见 `feedback_cos_hide_all_chars` 记忆。

## 改 screen 的文本插值必须真渲染验证（强制）

**来源：3.5 线上事故（云鹤归 2026-07-16）**。状态面板里写了 `[southern_outcome_label]`——
但那是个不存在的变量（存在的是同名函数 `get_southern_outcome_label()`），Ren'Py 文本插值
只查变量、不调函数。凡本版亲自南下过的玩家，从第二章起点开状态面板必 NameError 异常屏。

**为什么三道闸全漏了**：renpy lint 不查 screen 插值的变量存在性；三步剧本扫描只管立绘；
端到端整局跑通两遍但 harness 接管了 call_screen——那个 screen 从未被真渲染。

**规矩**：凡新增/修改 screen 里的 `[变量]` 插值，必须用 harness 真渲染该 screen 一次
（`renpy.show_screen(...)` + `renpy.screenshot(...)`，置好相关变量后截图确认），
**不接受**对源码的子串检查当验证——那个模式已三次把自己注释/坏代码匹配成"通过"
（批41 注释当调用、批45 注释当错词、批47 坏插值当存在）。

## 每次改完剧本必跑（强制，不能跳过）

**无论改动多小**（加一行叙事文本、改一个台词、插一段选项），完成后都必须跑下面三步，全部归零才算完成：

1. **`python scan_missing_portraits.py`** — 检查"对话行缺 show"。期望 `Total findings: 0`。有遗漏跑 `python fix_missing_portraits.py` 自动补，再跑 scan 确认。

2. **`python scan_narration_overlap.py`** — 检查"show 之后紧跟 ≥2 行连续旁白导致前一角色立绘残留"。期望 `TOTAL: 0`。有遗漏跑 `python fix_narration_overlap.py` 自动在旁白段前插入 `$ hide_all_chars()`。**注意**：插入 hide 后，原"同说话人继续说"的位置会变成缺 show —— 必须**重跑步骤 1 + 2 一轮**（先跑 scan_missing_portraits，有结果就 fix_missing_portraits；再跑 scan_narration_overlap，有结果就 fix_narration_overlap；来回迭代直到两者都 0）。

3. **手工扫 show 前防叠加覆盖** — 上两个工具不覆盖的兜底。用这段 Python 跑一遍改动过的文件：

```python
import re
from pathlib import Path
for path in ["game/xxx.rpy"]:  # 改成实际改过的文件
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        m = re.match(r'^(\s*)show\s+(\w+_img)\s+at\s+left\b', line)
        if not m: continue
        j = i - 1
        while j >= 0 and (not lines[j].strip() or lines[j].strip().startswith("#")): j -= 1
        prev = lines[j].strip() if j >= 0 else ""
        if not re.match(r'^(\$\s*hide_all_chars\s*\(|scene\s+bg\b|hide\s+\w+_img)', prev):
            print(f"{path}:L{i+1}  show {m.group(2)}  prev={prev!r}")
```

期望无输出。

## 为什么三步都要跑

- `scan_missing_portraits` 查"该 show 没 show"（演员没上台）
- `scan_narration_overlap` 查"show 之后连续旁白没清场"（演员下台了但立绘还挂在墙上）
- 手工扫描查"show 前没清场"（新演员压在旧演员身上）

三者是正交问题，只跑其中一个会漏。典型 bug：ch2_council 里"男爵说完话 → 两行旁白描述其他领主反应 → 男爵立绘仍在"——这正是 `scan_narration_overlap` 捕获的盲区。

## 发布 / 打包 / wx build 之前必跑（强制）

安卓打包另需先运行 `python Tools/prepare_android_ime.py --sdk "RenPy SDK路径" --apply`，
再去掉 `--apply` 检查返回 0。该步骤仅对本游戏包名使用普通文本输入类型，
避免 SDL 默认的可见密码类型干扰中文输入法；保留其他游戏原行为。
升级 SDK 后遇到源码不匹配须重新核对，不可绕过检查。Java 编译和真机输入
验证是独立步骤，脚本通过不代表玩家设备上的中文输入已经验证。

**`python prepare_release.py`** — 验证 `game/msyh.ttf` 字符集与当前 .rpy 内容一致。

- exit 0 = 字体已最新, 可以 build
- exit 1 = 有新字, 已自动重生成, 必须 commit `game/msyh.ttf` 后重新 build
- exit 2 = subset_font.py 失败, 排查后再试

**Why**: pre-commit hook 只在 commit 时刷字体。如果 build 流程从 working tree 直接打包（典型: 第三方 wx 转换工具），最近一次没 commit 触发就漏了——玩家会看到方框/缺字（栀子 2026-05-01 反馈正是此因，"踞"字旧字体没有）。

## 改了 Character / 立绘资源 / CHAR_IMG_TAGS 时额外补一步

- 新增/改名角色立绘：同步更新 `CHAR_IMG_TAGS`（`char_helpers.rpy`）、`images_def.rpy` 的 image 声明、`_all_portrait_chars` 列表、`characters.rpy` 的 `image=` 参数——四处必须对齐。scan 脚本的 `MANUAL_IMG_TAG` 字典如涉及也要加。

## 新增内容必查资源需求（强制，2026-07-30 用户规矩）

任何新增剧情/场景/结局/角色落码后、提交前，过一遍四项资源检查，结论写进提交信息（哪怕全是"复用现有"也要写明复用了什么）：

1. **配乐**：新场景用的曲子是专属还是借用？借用是否语境成立（借≠错，语境错才是错）。
2. **音效**：有没有"该响没响"的时刻（门/兵器/海浪/人群）？引用的 sfx 文件必须真实存在——`play_music/play_sound` 有 `renpy.loadable` 防护，缺文件**静默失效不报错**，肉眼查不出来，必须核对文件名。
3. **美术**：新场景的 bg 是专属图还是别名顶替？顶替是否视觉穿帮（村庄用集市图这种玩家能感知的要记入资源清单）。新角色立绘走 CHAR_IMG_TAGS 四点对齐（见上节）。
4. **UI**：新界面元素是否在用文字顶替图形资产。

判断标准（2026-07-30 用户补充）：**自主判断，要求高质量**。四项检查不是打勾走过场——每一项都以"玩家会不会觉得廉价或穿帮"为标尺自己下判断，不以"能不能凑合"为标尺。借用资产的举证责任在借用方：语境成立才叫复用，语境勉强就该提新资源需求。拿不准时倾向于提需求（列进清单让用户决定），而不是默默凑合。

需要新资源时：零成本路径优先（换绑现有资产/命名修正）；AI 生成走既有管线（suno 配乐 / elevenlabs 音效 / gpt-image 立绘），按量计费先报预估费用征得用户同意。

## 不要做

- 不要用 `config.all_character_callbacks` 自动清立绘 — 毁双人同屏。
- 不要在 `at right` 前加无 except 的 `hide_all_chars()` — 会清掉 at left 的对方。

## Claude Code 工作流强制约束

**2026-07-11 用户新令（覆盖旧的"先报告等审"模式）: "之后有问题直接修，不进待修。"**

1. **发现问题直接修, 不积压 backlog / 待修清单**。修完必须: 跑上面的三步扫描 + lint → 当场 commit → 在回复里报告改了什么和为什么。
2. **例外仍要先问用户**: 破坏性操作（删内容/重做系统）、方向二择（两种改法差异大）、需要真机 playtest 才能定的数值手感。
3. **每次落盘后立即跑 `git status`**, 发现工作区累积超过 1 个未 commit 主题立即停下来 commit 或报告拆分。
4. **"调研不改代码"指令必须严格遵守** — 用户明确说只调研时, 任何"我顺手修了"都视为越界。

（历史背景: 旧规则源自栀子 T+8 批的失控教训——积压 7 件未 commit、6 项 bug 未审 diff。新令解决的是反向问题: 待修清单越积越长。核心不变: 小步 commit、修完可追溯、报告透明。）
