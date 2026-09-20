# 修复前 UI 星号清单

| 位置 | 原始内容 |
|---|---|
| `attr_system.rpy:309` | `( 80,  101,  "誓盟",   "#1abc9c", "★"),` |
| `attr_system.rpy:319` | `return ("誓盟", "#1abc9c", "★")` |
| `balance.rpy:202` | `text "* 核心属性" size 18 color "#d4a942" font "msyh.ttf"` |
| `balance.rpy:260` | `text "* 角色好感度" size 18 color "#d4a942" font "msyh.ttf"` |
| `characters.rpy:347` | `"all_friends":      ("八面玲珑", "所有角色好感度达到60以上", True, "* 隐藏成就"),` |
| `combat.rpy:1616` | `text "* 行动" size 15 color "#d4a942" font "msyh.ttf" yalign 0.5` |
| `combat.rpy:1872` | `text "* 物品" size 20 color "#d4a942" font "msyh.ttf" xalign 0.5` |
| `combat.rpy:1942` | `text "* 战斗胜利 *" size 36 color "#d4a942" font "msyh.ttf" xalign 0.5 outlines [(3, "#000000cc", 0, 0), (5, "#d4a94220", 0, 0)]` |
| `combat.rpy:1988` | `text "*" size 16 color "#2ecc71"` |
| `combat.rpy:2427` | `text "* 战斗即将开始" size 26 color "#d4a942" font "msyh.ttf" xalign 0.5 outlines [(2, "#000000cc", 0, 0)]` |
| `companions.rpy:647` | `text "*" size 12 color _c_morale_color xalign 1.0 yalign 0.5` |
| `companions.rpy:653` | `text "* 可招募" size 13 color "#6a5e4880" font "msyh.ttf"` |
| `companions.rpy:783` | `text "* 战斗属性" size 15 color "#d4a942" font "msyh.ttf"` |
| `companions.rpy:807` | `text "* 特殊技能" size 15 color "#d4a942" font "msyh.ttf"` |
| `companions.rpy:825` | `text "* 装备" size 15 color "#d4a942" font "msyh.ttf"` |
| `companions.rpy:833` | `text "* 出战管理" size 15 color "#d4a942" font "msyh.ttf"` |
| `crafting.rpy:358` | `text "* [_rc_label]" size 13 color "#6a5e48" font "msyh.ttf"` |
| `crafting.rpy:401` | `text "*" size 10 color _r_status_color xalign 1.0 yalign 0.5` |
| `effects.rpy:381` | `$ icon = "心" if is_rel else "*"` |
| `effects.rpy:797` | `text "*" xalign 0.5 yalign 0.5 size 24 color "#ffd700"` |
| `effects.rpy:801` | `text "* 成就解锁" size 13 color "#d4a942"` |
| `effects.rpy:1346` | `$ _cs = ui_icon("ico_star", 20)` |
| `extras.rpy:67` | `$ _hdr_codex = ui_icon("ico_star", 22)` |
| `extras.rpy:71` | `text "*" size 24 color "#d4a942" yalign 0.5` |
| `extras.rpy:1045` | `text "* New Game+" size 20 color "#ffd700" font "msyh.ttf" xalign 0.5` |
| `gallery.rpy:96` | `$ _hdr_scene = ui_icon("ico_star", 22)` |
| `gallery.rpy:100` | `text "*" size 20 color "#d4a942" yalign 0.5` |
| `gallery.rpy:156` | `$ _hdr_char = ui_icon("ico_star", 22)` |
| `gallery.rpy:160` | `text "*" size 20 color "#d4a942" yalign 0.5` |
| `gallery.rpy:237` | `("audio/music/main_theme.ogg", "主旋律", "权谋之庭主题曲", "*", None),` |
| `gallery.rpy:243` | `("audio/music/victory.ogg", "凯旋", "胜利的欢呼", "*", "chapter5"),` |
| `gallery.rpy:477` | `text "*" size 24 color "#d4a942" yalign 0.5` |
| `gallery.rpy:522` | `text "*" xalign 0.5 yalign 0.5 size 22 color "#ffd700"` |
| `gallery.rpy:526` | `text "*" xalign 0.5 yalign 0.5 size 22 color "#2a2040"` |
| `screens_custom.rpy:12` | `"reputation": ("*", "声望", "#2ecc71"),` |
| `screens_custom.rpy:170` | `$ _hdr_stat = ui_icon("ico_star", 18)` |
| `screens_custom.rpy:174` | `text "*" size 18 color "#d4a942" yalign 0.5` |
| `screens_custom.rpy:325` | `text "* 声望" size 14 color "#e0d8c8" xsize 70` |
| `screens_custom.rpy:450` | `$ _hdr_rel = ui_icon("ico_star", 18)` |
| `screens_custom.rpy:454` | `text "*" size 18 color "#d4a942" yalign 0.5` |

## 修复后对照

| 页面/用途 | 修复前 | 修复后 |
|---|---|---|
| 状态面板（6处） | 核心属性、人物关系前的星形图和缺图星号；声望的星号数据/兜底 | 删除装饰；保留标题、声望专用徽记、数值 |
| 同伴管理（6处） | 士气星号；可招募、战斗属性、特殊技能、装备、出战管理前的星号 | 士气改用已有状态名称；其余只留标题 |
| 制作（2处） | 配方分类前星号、成功率旁彩色星号 | 删除；保留成功率文字及其颜色 |
| 战斗（5处） | 行动、物品、胜利、即将开始标题及声望奖励星号 | 删除；保留操作、结算数值和标题 |
| 画廊/音乐/成就（9处） | 场景/肖像标题星形与兜底；两首音乐兜底；成就标题及徽章兜底星号 | 删除标题装饰、音乐星号兜底；成就保留实际徽章，无专属图时使用现有奖杯/锁图标 |
| 属性与成就浮层、结局（4处） | 属性缺图星号、成就缺图星号、成就标题星号、全结局完成星形 | 属性保留名称与变化值；成就兜底改为现有奖杯；标题装饰删除 |
| 人物图鉴/二周目（3处） | 图鉴标题星形及兜底、New Game+前星号 | 删除，仅保留标题 |
| 关系等级（2处） | 誓盟等级的★及边界返回值 | 删除★，保留誓盟名称、颜色及数值逻辑 |
| 隐藏成就提示（1处） | * 隐藏成就 | 隐藏成就 |
| 开发平衡面板（2处） | * 核心属性、* 角色好感度 | 只保留标题 |

总计40处源码引用；不是40个独立页面。此前背包/商店已删除的4处不重复计数。
排查范围：game下非测试Ren'Py源文件中的UI星号、星形字符及ico_star调用；
复查未发现剩余同类UI引用。代码注释中的TODO星号、乘法、打包通配符保留，
它们不会作为UI装饰显示。本次未将图片纹样中的每一个星形作为删除对象。

## 验证与资源

10个实际界面修复前、后均通过引擎渲染检查；截图分别位于本目录before/after。
另有同伴装备1例9断言、骑士制作2例7断言通过。
实际检查状态面板、成就和同伴截图；不把仅生成截图称为逐张审美验收。
立绘、旁白、canon问题扫描为零；lint保留测试入口不可达提示。
没有新增人物show语句，没有改变剧情、关系阈值、道具消耗或战斗数值。
复用现有语义图标；无需新插画、音乐、音效或配音。尚未打包发布。
