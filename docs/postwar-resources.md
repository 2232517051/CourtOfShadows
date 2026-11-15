# 战后篇资源检查

## 新背景

- `game/images/postwar/castle_spring.webp`：使用订阅内置 imagegen 实际生成，未调用付费图片 API；工具未提供可核验的具体型号。
- 以旧城堡外景为参考，保留城堡、山丘、桥与道路的构图，换成春季至初夏的绿色植被。原外景是明显秋色，不能直接用于新篇章。
- 已查看原图与生成结果：城堡完整、内陆山地、深蓝金鹰旗，无海岸、现代设施、画面文字或 UI。PNG 转 WebP 仅为导入格式转换。
- 附庸线使用议事厅、书房与无旗帜的农田背景，不用只有金鹰旗的城堡外景误示其已摆脱王后旗帜。
- 生成原件：`C:/Users/Administrator/.codex/generated_images/01a08bf5-f850-7b33-9b34-0b9002d05ee9/exec-4559e449-d04d-49b3-af4e-584fc123bc61.png`。

生成提示：Edit the existing castle exterior into a faithful spring-to-early-summer seasonal variant; preserve castle architecture, towers, bridge, path, distant hills and painterly realistic style; natural green foliage, softly overcast spring daylight, navy banner with gold eagle; intact inhabited castle, no battle, sea, new giant buildings, foreground characters, text or UI; quiet lower quarter for dialogue.

- `granary.webp`：本轮另行实际生成的石木粮仓、种粮箱、粮袋与秤台，用于选择公仓后的实际发粮场景。原件 `exec-c23fc71b-165c-45ea-8014-5b4e48e824c6.png`，与上方原件同目录。已查看透视、物件、背景文字与现代物品，无人物脸部或 UI。
- `fields.webp`：本轮另行实际生成的春季田渠和幼苗，用于田渠工程及初夏苗情、道路交接等乡间场景。原件 `exec-98f586e6-3389-4919-86d0-45d625e5f8ed.png`，与上方原件同目录。已查看幼苗、水渠、村庄与工具；未复用原村庄图中已成熟的庄稼。
- 两张新背景同样走订阅内置 imagegen，PNG 转 WebP 为导入格式转换。

## 复用依据

- `bg_council_hall`：实际查看为带桌椅的石砌议事室，适合听取各方陈述。未用原 `great_hall` 的沙发休息厅表现多人议事。
- `bg_study`：实际查看为书桌、书柜与烛光，适合私下分派职责和查阅旧账。
- 使用现有主角、奥尔德里克、艾琳娜、英格丽等立绘，出场受实际人物去留条件约束；普通书记保持不具名的叙述角色。
- `castle_calm.ogg`：领内日常议事；`hope.ogg`：初夏复查。沿用既有配乐，不在这轮额外提出 Suno 制作需求。返回原结局时恢复进入前曲目。
- `letter_open.ogg`：政治交涉文书；`coin_drop.ogg`：实际采购或发款成功后。没有另行生成或花费音效额度。
- 第五章未对这些场景绑定逐句配音；新增段落采用同样的文字呈现，不拿旧语音对应新台词。
- UI 复用现有剧情、选项与变动记录界面，没有新增或重新设计 UI，故没有以代码冒充本轮 GPT Image 界面设计。

实机可读性、字号与遮挡结果在最终验收记录中记录；本资源清单不代替运行验收。

## 2026-11-15 复查补充

初夏巡视诊所原先错误地使用议事厅；现有药剂师住宅只有药柜和壁炉，也不适合表现分隔床位。已实际调用订阅内置 imagegen 新增 `game/images/postwar/clinic.webp`，并在真实剧情的诊所复查段接入。已查看生成图与 1.5 倍字号实机截图，床位、布帘、洗涤盆和夏季绿叶符合场景，无现代医疗设施。没有新增 UI 设计、音乐或付费音效需求。

原件：`C:/Users/Administrator/.codex/generated_images/01a08bf5-f850-7b33-9b34-0b9002d05ee9/exec-cec76c74-de61-4e9d-9b4f-1c11c6b07484.png`。仅转换为 WebP 导入，未声称可核验的模型小版本。

生成提示：Landscape 16:9 painterly realistic medieval European infirmary around 1347, modest northern castle-town, limestone and oak beams, simple wooden beds, linen partitions, clear aisle, washing basin and herb shelf, early-summer window light and green leaves, muted blue blankets; no people, blood, modern equipment, text or UI; quiet lower quarter for dialogue.
