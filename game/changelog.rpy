## ============================================================
## 更新日志 - Changelog
## changelog.rpy
## ============================================================

screen changelog_screen():
    tag menu
    use game_menu(_("更新日志"), scroll="viewport"):
        vbox:
            spacing 16

            ## 标题
            hbox:
                spacing 8
                $ _cl_ico = ui_icon("ui_chronicle", 26)
                if _cl_ico:
                    add _cl_ico yalign 0.5
                else:
                    text "【卷】" size 24 color "#d4a942" yalign 0.5
                text "更新日志" size 26 color "#d4a942" font "msyh.ttf"

            null height 8

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.13.0" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 序章至第二章的18个选择现在会在后续剧情中得到回应" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 旧存档中有3个选择未被记录，需回溯或新开存档才能触发" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 普通和困难难度加入每章属性成长上限，超出后增益按四分之一计算" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正了18处不符合西式中世纪背景的称谓和用语" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 游戏图片更换为更小的格式，安装包体积减小" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.12.0" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 新增战后篇，涵盖六类结局从战争结束至多年尾声间的春季到初夏可玩剧情。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 玩家可安排粮食、修缮、守军轮值、路线专属事务、人物协作及补助等管理事项。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 粮仓诊所望楼建设、救灾难民政策、商会约定及人物关系将影响可选方案与结果。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 新增春季城堡、粮仓、农田及诊所四张背景图。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 战后篇位于多年跳转前，请读取更早存档进入。" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.11.4" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 新增变动记录，追踪选择、属性、金币及物品增减，支持查看背包与收藏。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补齐父亲书信等收藏并修正资料，父亲小刀可用，背包满时物品暂存待领。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 宴会前准备影响后续选项，密码课新增解读选择，增强策略深度。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复商人合同预付款、首月结算及购买情报的金币扣付与重复领取问题。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 核对正规军、民兵、盟军及后勤人数，修正后勤误算战兵及盟军重复加入。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复证据知情、物品持有、救援返程及饥荒季节等剧情连续性问题。" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.11.3" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 序章新增六岁随父查路及家庭晚餐，十一岁警报时可选择传信或照顾避难孩童。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 童年经历在第一章巡视回忆与避险选项中得到回应，该机制不额外增加角色属性。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第一章巡视归途新增固定遭遇，支持二维战斗补给或避战求援，保留胜败撤退后果。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 新增城堡避难庭院背景，丰富场景细节，提升避难期间的视觉沉浸感与叙事氛围。" size 14 color "#c8b890" font "msyh.ttf"


            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.11.2" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 修复第三章森林草药师调查重复触发及奖励重复领取，兼容已有进度。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 童年草药、毒草及禁书选择将影响成年后的学习、调查与谈判条件。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正高属性小额奖励持续累加问题，调整困难模式危机判定减值逻辑。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 统一成功率预览与结算数据，重做危机选择及骰子结果的用户界面。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 优化背包装备、金币及属性图标显示，移除主菜单宣传PV入口。" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.11.1 · 宫廷会谈与战前筹备" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 调整宫廷会谈与奥尔德里克的对白，使措辞、语气和句间衔接更加自然。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补充王室援助、贡款减免、驻军承诺和军情报告的后续剧情。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 让侦察、修缮城防与疏散村民的选择影响后续备战和交锋。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补充教堂调停中暂不表态的后续反应，并兼容旧存档。" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.11.0 · 行装与交锋" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 武器与护甲可以在背包中装备，人物外观和战斗属性随之变化。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 多场剧情交锋接入可操作战斗，装备、补给、伤势和部分战斗结果会影响后续剧情。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补齐物品领取、制作、交易和出发前整备，新增背包入口与首次使用引导。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 重做战前准备、战斗补给和物品交接等界面，补充物品插图与战斗音效。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正遗诏、私印和父亲死因相关的知情衔接，润色本次新增与修改的剧情文字。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 调整安卓取名界面的输入类型，改善中文输入法兼容性。" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.10.1" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 移除云端存档同步功能，仅保留本地手动、自动及快速存读档。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 少年成长背景改为王廷侍从教育，相关回忆片段已统一适配。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 调整父亲和旁白关于信任的提示文本，保留忠臣关系与情报奖励逻辑。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正北境自立结局的战争时间线，补足守军轮换与财政开支细节，润色尾声叙事。" size 14 color "#c8b890" font "msyh.ttf"

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "v3.10.0 · 领地建设与战前整备" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    text "· 第一至三章结尾各可下令修缮一处现有房舍，后续章节验收成果。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第二次建设若选诊所，可赶在第三章瘟疫前启用。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第四章末从已建成的设施中选一项做战前整备。" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第五章根据你的建设和整备选择呈现不同效果，已获属性不会重复结算。" size 14 color "#c8b890" font "msyh.ttf"

            ## ── v3.26 (商店版 v3.9.4) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.26" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "补正 · 商店版 v3.9.4" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.09.05" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "剧情补正（玩家反馈）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 第四章王后夜戏：已从父亲日记或证据得知王后嫌疑的玩家，「坦诚」不再是真心话，而是明知故演的软刀子，旁白与结果随之改变" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 未读日记的玩家保持原有真心版本，王后的反应不变" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.25 (商店版 v3.9.3) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.25" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "回应 · 商店版 v3.9.3" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.09.04" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "新剧情：格伦瓦德对峙（玩家反馈）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 第三章末，冯·哈根男爵率三百铁骑越境进驻格伦瓦德村。列阵逼退、以计智退或以粮换退兵，北境各家都在看" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 在格伦瓦德站出来过的领主，第五章前哨战后可直接发动「统一北境」，坎贝尔、莫林、瓦特三家派兵助战" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 新增专属场景图「格伦瓦德对峙」，已入画廊" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "平衡：铁腕会战数值收紧" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 属性权重提高、判定阈值上调：普通难度乱点从九成完胜降到五成上下，准备充分仍可完胜" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 困难难度阈值改为 +3，简单难度放宽到 -6" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.24 (商店版 v3.9.2) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.24" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "校正 · 商店版 v3.9.2" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.31" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "关键修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 杀父案线索拆分为中毒方式、执行者与幕后主使，第三章证据不再提前开放真相结局" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正终局候选计算，任何合法状态都至少保留一个可选结局" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 章节选择统一经过新周目初始化，不再跳过难度、命名与初始装备" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "界面与无障碍" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 手机端长选项支持滚动，150% 字号下仍可查看并选择全部路线" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 字号与高对比设置改用引擎原生偏好，切换后即时生效" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正战斗与锻造界面的百分号重复显示" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "剧情与结局（玩家反馈）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 铁腕会战兵力改为按属性、治理与盟友动态计算，王后军与男爵军先在石桥谷互耗，不再是三百人打三千人" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 前哨战大胜后可乘胜拆散男爵联军，六位北境领主签共同防务约书" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 决定性胜利并统一北境后新增「北境自立」政治尾声，三万蛮兵压境的边战终于登场" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 铁腕线新增战败结局，府库与声望见底会拖累会战" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.23 (商店版 v3.9.1) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.23" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "拾遗 · 商店版 v3.9.1" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.30" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "未解锁" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 角色图鉴与收藏品未解锁格问号换挂锁" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 结局列表未解锁条目圆点换挂锁" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "控件" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 领主面板右上角 X 关闭键换图形按钮" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 难度选择界面选中项大于号换箭头图形" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 抉择回顾选项与结果间 -> 换箭头图形" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 存档翻页 << 与 > 不对称，统一为 « »" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "标记" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 操作指南等六处标题星号换菱形浮雕" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 五处【汉字】占位符换卷轴、触屏等图形" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.22 (商店版 v3.9) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.22" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "纹章 · 商店版 v3.9" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.30" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "界面图形化" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 103 件鎏金浮雕纹章图标替换全部汉字占位符" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 章节徽章 7 枚：卷轴/金鹰/船锚/双旗/百合/塔楼/交叉剑" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 结局徽章 9 枚 + 南境 5 枚" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 属性图标 6 枚：铁拳握剑/钱袋/圣杯/剑穿心/桂冠星/匕首面具" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 难度选择图标 3 枚：羽毛笔盾/剑盾/三剑" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 成就六类别徽章、音乐十类别徽章替换星号文字" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 对话框底板、名牌、选项按钮、存档槽等控件图形化" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 复选框、单选钮、滚动条、确认框、通知条全部换图" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "角色与地图" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 角色图鉴与关系面板首字占位换为立绘裁切头像" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 世界地图重做为手绘羊皮纸王国全境图，12 地点各有纹章" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 难度选择界面图标布局错位修正" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 画廊全屏查看器立绘裁切修复" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.21 (商店版 v3.8) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.21" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "南渡 · 商店版 v3.8" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.30" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "新内容" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 第九结局「南渡」：战前抉择新增南下出海路线，仅走过南境的玩家可见" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 与赛琳定情的玩家可在潮汐港登渡鸦号，孤身南渡走另一条航线" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 南渡路线含临行留信、四天翻山、战局永不揭晓三段叙事" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 南渡结局专属主题曲「远渡」" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "视听升级" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 九个结局各配专属揭幕 CG（避脸物件空景构图）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 九个结局各配揭幕配乐，凯旋 / 丧钟 / 残局三色分轨" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第五章守城战补齐箭矢、火油等此前静默的战斗音效" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 新增拆信、金币、雷鸣、心跳、拔剑冲锋等 17 处音效" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "美术" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 20+ 张背景新增或归位，村庄、酒馆、药草园、墓地等不再借用错图" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 海港城与潮汐港各有独立背景；6 张库存背景接入对应场景" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 夜间场景配上真夜景背景；主菜单更换暗金定制 logo" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "角色与画廊" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 表情差分调用量翻三倍；联姻线英格丽新增三种表情" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 恋爱线亲密立绘「闪脸」修复；画廊扩容全部新图入册" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· CG 查看器裁切修复；TapTap 触屏按钮反馈音补齐" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.20 (商店版 v3.7) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.20" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "全篇文案体检 · 商店版 v3.7" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.28" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "文案修订" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 序章至八结局、南境外章、全支线逐句审校，652 处修订" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 清除穿越时代的现代用语与不当比喻" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 删除空洞格言腔收尾与段内复读" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正季节、场景、时间线事实错误" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正人称代词错位" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 影之王结局两条告别分支各写独立台词，不再共用" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 清理一套未生效的旧数值公式代码" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.19 (商店版 v3.6) ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.19" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "夜宴可赴，亦可不赴 · 商店版 v3.6" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.28" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "新内容" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 第三章赴约之夜新增抉择门：暗百合之约现在可以选择不赴" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 不赴约进入全新铁刺派调查线，含渗透集会与四种处置路径" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 四种处置结果在第四、五章各有后续回响，结局命运表新增对应条目" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 新关键人物登场（不赴约路线限定）" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "便利性" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 章节选择页新增「带档开始」，载入该章开头自动存档继续游玩" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 快捷菜单新增「跳抉择」按钮，附确认框防误触" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 长按快进彩蛋转正，确认弹窗已汉化" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 注：自动存档从本版起积累，先经过一次章节开头，该章「带档开始」方可出现" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "文案修订" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 商人卡尔场景对白、南境证据链叙述等十余处对白与叙述打磨" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复王都与英格丽会面后立绘卡住不动的问题" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.18 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.18" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "文本终审 · 界面修复" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.11" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "文本终审" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 全篇旁白与台词终审一轮：删掉一百五十余处说教式收尾、格言腔和空洞比喻，把话还给人物和事" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 决战平衡完成全量推演验证：常规打法稳拿完胜，代价换来的惨胜只属于真正艰难的路" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复同伴招募与名册界面、锻造界面在特定情况下报错的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复「臣服」结局尾声与北疆开场两处立绘缺失" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.17 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.17" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "七近卫兑现 · 结局尾声 · 选项修缮" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.05" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "剧情兑现与结局" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 先王七近卫的下落全部收口——影卫、铁刺、暗焰三支的恩怨在正文与结局中交代完整" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 「臣服」「城破」两个结局补上完整尾声；八个结局的主要角色都有了自己的收场" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 雷恩、奥尔德里克、艾琳娜等人的性格弧线贯穿五章，不再前后脱节" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复：第五章战前答应与王子结盟后，这条线不再无疾而终——信使会来讨你的答复" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "选项修缮（感谢玩家指出）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 高属性专属选项以前总带半句解释，比别的选项长一截，等于把「选我」写在脸上——已全部剪平，选项好坏请自己判断" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 全篇旁白与台词再打磨近百处；片尾新增「玩家反馈」鸣谢名单" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.16 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.16" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "建设入主线 · 结局收束 · 政治联姻" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.07.02" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "政治联姻线「盟约」" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 全新剧情线：北疆议会提亲（第三章）→ 王都会面（第四章）→ 婚约（第五章），与艾琳娜恋爱线互斥" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 英格丽在终章军议、决战前夜均有戏份；「议会的兵」在会战中真实兑现；五个结局各有联姻镜像 + 新成就「盟约联姻」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 提亲回信「先拖着」不再静默等同婉拒——北疆会有回应" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "城堡建设接入主线（玩家反馈：建设与游戏关联度不强）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 第二章新增建设工程与旱灾危机事件；一周目最多可建三座建筑" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 建筑真正改变剧情：粮仓可化解旱灾并支撑围城；诊所决定第三章瘟疫走向与伤兵存活；望楼提前预警敌军；学堂在王子夜谈与结局中回响" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "结局收束（玩家反馈：终选模糊 / 收尾仓促）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 毒药公爵新增完整尾声「公爵府的最后一冬」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 终章九个抉择的提示改为写明实际后果；决策前新增幕僚盘点；「加入男爵联军」有了专属的战场与结算文本" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 七个结局补齐雷恩、奥尔德里克、艾琳娜、暗百合等主要角色的下场；属性结算移至全部尾声之后，不再打断故事" size 14 color "#c8b890" font "msyh.ttf"
                    null height 8
                    text "选择深度与伏笔回收" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 39 处中期关键选项加入真实取舍与剧情走向差分" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 商会会长克劳斯的「这事没完」兑现；商人卡尔的复仇往事与结局归宿；世纪婚礼格雷伯爵后续；根卫暗记等十余处一次性钩子全部落地" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 全篇 200 余处旁白措辞修订；渗透调查加入成败判定；困难模式会战更具挑战；修正多处前后矛盾与重复揭示" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.15 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.15" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "时间线 / 自述一致性修正" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.06.08" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "叙事时间线一致性（真相大白线玩家反馈）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 母亲画像「保留二十年」修正为「十五年」：母亲在主角七岁病逝，主角现二十二岁，应为十五年" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 艾琳娜往事去矛盾：删去「幼年被卖到城堡、老夫人收留教我识字」自述，改为从城堡老人处听闻老夫人——与第三章揭示的间谍身份（五年前王后派来、第四个任务）一致" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 队长雷恩跟随老领主年数统一为「十二年」，与其十二年前落难获救的往事吻合（此前主线说五年、第一/四章扩展说十五年，互相打架）" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## ── v3.14 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.14" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "AI 味第三轮清洗 + balance pass" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.05.18" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "AI 味清洗第三轮（打遍天下无敌手 4 星反馈）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 禁用清单扩 13 → 17 类，新加角色出戏 / 旁白说教 / 反派话太正确 / 抽象大词 / 选项均匀化 5 子类" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 全项目清洗 18 处（chapter1-5 主线 + interludes 章间 + ending 收尾）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 玩家审查直接抓的两条新规则：「躲」改「逃避」/「X 很 A，很 B」双形容词对仗删整句" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "属性 balance pass（洋溢 + 千品反馈持续推进）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· menu 属性锁批量加：17 → 131 处，6 大属性真的影响选项可见性" size 14 color "#c8b890" font "msyh.ttf"
                    text "· reputation 检定 1 → 14 处，不再是纯展示数值" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 检定阈值批量上调：低门槛 30/35/40 → 40/45/50（>=50 以上保留）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· chapter5 关键 menu 加配对扣减：谈判让步扣 power / 阴谋反间扣 reputation" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "bug 修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 修 3 处全锁 menu 保底（chapter4 王后税法 / chapter5 战后处置 / chapter3_expansion 暗百合）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 每个 menu 至少留 1 个无属性 condition 选项，防玩家属性不达标卡死" size 14 color "#c8b890" font "msyh.ttf"
                    text "· Måneskin 反馈：Elena 主线坦白事件闭合加 flag set，修森林夜话重复说秘密" size 14 color "#c8b890" font "msyh.ttf"

            null height 8

            ## ── v3.13 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.13" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "玩家反馈批量修复 + 平衡推进 + 系统优化" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.05.11" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "阿威克反馈（4 处全闭环）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 第一章加主角内心清点资源段（卫队 / 老管家 / 城堡 / 金鹰印戒），缓解「天崩开局」感" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第二章渡鸦旅店加武力路线钩子：高 power 玩家可雇佣兵长期签约" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第三章失踪事件加武力路线钩子：高 power 玩家可联合三家领主家臣 300 人搜山" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第二章艾琳娜首谈加 5 行内心独白：「她至少站在你这边」" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "阿巴阿巴反馈（主角带疤立绘）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 主角脸上的疤痕现已落实到立绘：第三章遇刺后自动切换「带疤版」（4 张表情变体）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· canon 终于在视觉层呈现（剧本明示已久但立绘未跟上）" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "终章节奏 + 戏剧深化" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 北城反馈「终章稍微有点赶了」：第五章最终选择后加共用「决定后的夜」呼吸段" size 14 color "#c8b890" font "msyh.ttf"
                    text "   大厅众人散去 → 主角独上城墙 → 陪伴分支 → 天明回大厅 → 进入结局" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第三章主教对峙加「起誓」第 4 选项（faith ≥ 30）：以艾登家纹章起誓换主教信任" size 14 color "#c8b890" font "msyh.ttf"
                    text "   成功拿到先王遗诏 + 主教好感大增；失败空手而归，证据链残缺" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "属性反馈感大幅提升（千品反馈持续推进）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 全章节新加 8 处属性专属 menu 选项（覆盖 6 stat × 阈值梯度 25-70）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 阴谋路线加 8 处属性扣减（伪装 / 暗中 / 反间 / 收买 / 监视盟友 等场景）" size 14 color "#c8b890" font "msyh.ttf"
                    text "   让阴谋手段有持续成本压力，不再「选什么都没代价」" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "艾琳娜路线深化（云反馈「满好感无视觉/感情线打磨」）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 高好感（rel_elena ≥ 80）或确认恋爱后，艾琳娜立绘自动切换「亲密版」" size 14 color "#c8b890" font "msyh.ttf"
                    text "   表情更柔和 + 眼神温和 + 脸颊微红，给玩家「她对你不一样了」的视觉反馈" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第四章花园握手后那夜加独处段：北方银带 / 走山路五天 / 一起回去看星空" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "其他打磨" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· AI 味金句清洗：清除多处对仗 / 升华式收尾旁白（保持沉浸感）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 跨作品 canon 一致性审核：管家年龄链 76 岁验证 + epilogue 年份 1352 确认" size 14 color "#c8b890" font "msyh.ttf"

            null height 8

            ## ── v3.12 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.12" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "玩家反馈修复 (月光疾风)" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.05.11" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "月光疾风反馈（1 处）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 真相结局加王后自请退位分支：rel_queen ≥ 50 + 王子同盟未叛时，王后" size 14 color "#c8b890" font "msyh.ttf"
                    text "   不再被公审，而是深夜与主角私下谈心后自请去修道院静修。" size 14 color "#c8b890" font "msyh.ttf"
                    text "   原反馈：「王后也不是十恶不赦之人，应该让她自己放下」" size 14 color "#c8b890" font "msyh.ttf"

            null height 8

            ## ── v3.11 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.11" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "玩家反馈批量修复 (栀子 + 北城)" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.05.10" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 栀子 batch 11
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "栀子热心玩家反馈修复（10 处）" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 救王子失败分支地点修正：从山林营地汇合，不再误说「爬出王宫」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 铁箱选项：主角拿走羊皮卷+印章+便笺，而非「看过即合上」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 艾琳娜亲密关系下的旁白改写：「这五年她都在你身边」（去除突兀用词）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 奥尔德里克报告：村庄请愿改为月夜祭奠老领主，不再是无下文悬念" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 民生优先选项分支生效：选了「亲自去村庄」后，章间不再重复报告" size 14 color "#c8b890" font "msyh.ttf"
                    text "· pacifist 隐藏成就 dead code 修复：加触发条件可正常解锁" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 主教/院长「念珠」→「祈祷珠」：西方教会用语统一" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 艾琳娜首次坦白时序：去除对玩家「已知间谍身份」的假设" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 奥尔德里克服务年数 50→近 40 年，年龄回到「七十多岁」：跨作品 canon (前传 1316 年 40 岁入门→ 1352 年 76 岁)" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修道院专长选择半年违和：加「贵族子弟破例提前」hand-wave 解释" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 北城 batch 6
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "北城反馈伏笔回收（6 处）" size 18 color "#1abc9c" font "msyh.ttf" bold True
                    null height 4
                    text "· 序章欺负主角的费利克斯：chapter2 格雷伯爵书摊段加子辈对比 cameo" size 14 color "#c8b890" font "msyh.ttf"
                    text "· Marcus 后续亮眼戏：chapter2 集市段扩展为暗中盯梢保护者" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 街头救济男孩重逢：chapter4 王都贫民区段「乌鸦」少年闭环" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 艾琳娜父亲死因：chapter5 重逢戏揭示——王宫文书撞见暮色之露被灭口" size 14 color "#c8b890" font "msyh.ttf"
                    text "· truth 结局艾琳娜 closure：5 年后核对受害者名单，给「真相能给人的交代」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 暮色之露下毒最后一环：chapter3 揭示酒窖管事汉斯（已灭口）" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 千品 batch 9 (balance pass 部分)
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "声望条件 menu（5 处新增，回应「reputation 几乎纯装饰」）" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 第四章 格雷伯爵书摊（声望≥60）：以平等姿态回应——你的名声已传到王都" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第四章 王后觐见（声望≥60）：以领地民望做担保——王后给额外奖励" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第四章 王都宴会（声望≥50）：以名声做姿态——让大厅的人围过来听你的故事" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第五章 战前动员（声望≥60）：亲自巡视——声望本身就是力量（防御加成 +4）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 治理-高税事件（声望≥50）：亲自下村——以民望让百姓自愿撑过这段" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 完整 balance pass（属性扣减 / menu 锁 60+ / 阈值上调 / UI 飘字）下版陆续上" size 13 color "#8a7e60" font "msyh.ttf" italic True

            null height 16

            ## ── v3.10 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.10" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "角色死亡状态一致性审计" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.31" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 暗百合死亡状态
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "暗百合被摧毁后的「复活」修复（10处）" size 18 color "#e74c3c" font "msyh.ttf" bold True
                    null height 4
                    text "· 第四章：地图标注、章末旁白不再无条件提及暗百合据点和暗处注视" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第四章：王后对话新增已摧毁分支——「被你铲除的叛逆分子」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第四章扩展：灰区暗百合标记新增已摧毁分支——「旧标记，余党还没来得及清理」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第五章：Elena列举势力、地图描述、战局旁白不再无条件提及暗百合" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 幕间：驿站老板暗百合涂鸦传闻新增已摧毁分支" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 随机事件：丰收节传单不再硬编码暗百合标记，改为通用可疑人物" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 同伴系统：暗百合密探「影」在组织被摧毁后不再可招募" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 弗雷德里克王子
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "弗雷德里克王子背叛后的「复活」修复（3处）" size 18 color "#f39c12" font "msyh.ttf" bold True
                    null height 4
                    text "· 真相结局尾声：被背叛时写信对象改为「摄政议会」而非「弗雷德里克国王」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 真相结局审判：判决交给「摄政议会」而非「弗雷德里克国王」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 影之王结局：新增prince_betrayed专属分支——背叛叙述而非「他以为你是朋友」" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.9 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.9" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "死旗激活 & 叙事补强" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.31" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 死旗激活
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "死旗激活（设而未检的flag全面启用）" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 第五章议事厅：奥尔德里克请战、队长重申誓约、艾琳娜私下嘱令、主教全力支持等条件对话" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第五章扩展：主教献出教会老兵、艾琳娜汇报敌军补给弱点、密道引导加成、百合双面间谍情报" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 第五章扩展：新增「用把柄反威胁男爵」菜单选项（需baron_blackmail_option）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 结局篇：队长回忆五年前誓言、王后最终处置分支、男爵命运分支、百合双面遗产、奥尔德里克老兵回忆" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 共激活11个死旗，新增1个条件菜单选项，所有触发均为if条件包裹，不影响原有流程" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 叙事补强
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "叙事一致性补强" size 18 color "#f39c12" font "msyh.ttf" bold True
                    null height 4
                    text "· 补强父亲身份：序章暗示先王对父亲的特殊信任，第一章老兵旁证「国王交给最信得过的人」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补强男爵低爵：海因里希解释男爵故意不升爵——「男爵养私兵没人管，伯爵养私兵就是威胁」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补强兵力叙事：奥尔德里克与主角确立「以小博大」战略定调——这点人守不住城，但能守住秘密" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 补强男爵双面身份：艾琳娜详述暗焰从王后情报网到反叛工具的演变——「暗焰是手段，反叛才是目的」" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.8 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.8" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "叙事矛盾全面梳理修复（第二批）" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.26" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 直接矛盾修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "直接矛盾修复" size 18 color "#e74c3c" font "msyh.ttf" bold True
                    null height 4
                    text "· 统一父亲发现艾琳娜身份时间：百合首领「三年」修正为「不到三个月」（与艾琳娜本人说法一致）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 统一队长来历：「父亲派小队偷袭地牢」修正为「鞭刑五十后流放，巡逻队在野外发现」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正队长回忆时间：「十二年前先王还在世」→「二十多年前」（先王二十年前驾崩）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正密道修建时长：「花了十年」→「花了好几年」（第十五年开始修，只剩五年）" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 叙事重复清理
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "叙事重复清理" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 艾琳娜身世从重复5次缩减为1次完整+4次简短引用（第4/5章深度对话、NPC支线）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 主教「伪善者」对话、「信徒被卖给王后」对话、「遗诏摄政人选」对话各去除重复段落" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 逻辑一致性
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "逻辑一致性修正" size 18 color "#f39c12" font "msyh.ttf" bold True
                    null height 4
                    text "· 双重/三重间谍回退修复：三重身份揭示后不再退回说「双重间谍」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 统一暗百合历史为「两百年」：「上百年」→「两百年」，「王国建立之初」→「两百多年」，「比王国还古老」→「和王国一样古老」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 施泰因伯爵夫人丈夫去世时间：早期对话去掉「去年」，改用模糊时间「在南方战役中战死」" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.7 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94220")
                hbox:
                    spacing 8
                    text "v3.7" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "CG跳过崩溃修复" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.25" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "崩溃修复" size 18 color "#e74c3c" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复第二至五章过场动画点击「跳过」后退回主菜单的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 根本原因：跳过函数调用 renpy.return_statement() 在 jump 进入的章节里落点错误" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复方式：改用 renpy.dismiss() 驱散暂停，各 cinematic label 自行检测跳过标志并自然返回" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.6 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94215")
                hbox:
                    spacing 8
                    text "v3.6" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "属性系统重构 & 好感度系统重做" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.25" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 属性系统重构
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "属性系统重构（布兰特设计哲学）" size 18 color "#f39c12" font "msyh.ttf" bold True
                    null height 4
                    text "· 引入五段阶位系统：每属性分5阶，每阶有专属名称与颜色（如「铁腕领主」「腹黑帝王」）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 阶位突破叙事弹窗：升阶/降阶时弹出专属文字，反映世界对你改变的反应" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 骰子判定系统：危机检定改为 1d10 + 属性加成 vs 难度，结果分大成功/成功/失败/大失败" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 路线印记系统：铁血/谋士/圣光/外交四条路线，积累3枚印记激活专属路线" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 高属性双面代价：权力/谋略/财富/信仰达到80时触发一次性负面事件" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 全局增益缩放（×0.4）：属性成长节奏更合理，专注某一属性需要跨越多章才能达顶" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 好感度系统重做
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "好感度系统重做" size 18 color "#e91e8c" font "msyh.ttf" bold True
                    null height 4
                    text "· 阈值突破弹窗：关系越过敌视/警惕/中立/友善/信任节点时弹出后果说明" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 章节被动效果：每章开头根据各NPC好感度自动应用属性加成/惩罚" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 奥尔德里克（信任）→ 谋略+4 / 深度敌对 → 谋略-4、声望-3" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 队长雷恩（信任）→ 权力+3、忠诚+3 / 深度敌对 → 权力-4、忠诚-4" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 主教马修斯（信任）→ 信仰+4、声望+3 / 深度敌对 → 信仰-5、声望-4" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 艾琳娜、冯·哈根男爵、伊莎贝拉王后亦有各自专属被动效果" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 章节开头汇总面板：清晰展示本章受哪些NPC关系影响及具体数值" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.5 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94215")
                hbox:
                    spacing 8
                    text "v3.5" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "叙事一致性全面修正" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.24" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 崩溃修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "崩溃修复" size 18 color "#e74c3c" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复第一章深化剧情结尾 AttributeError：rel_elena 属性引用错误导致崩溃" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 叙事一致性修正
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "叙事一致性修正" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 统一雷恩跟随年数：第四章扩展「二十年」修正为「十五年」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正管家奥尔德里克服务年数：「四十年」→「三十余年」，与主线三十年描述一致" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正结局中管家年龄：「七十岁」→「六十五岁」（十五岁入门五十年后）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正结局中管家台词：「跟了费雷恩大人」→「跟了您的父亲」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正父亲治理年数：「四十年」→「近三十年」（符合 1298-1347 时间线）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正费雷恩复活漏洞：第三章「已经死了二十年」→「早已秘密去世」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正第四章扩展情报「大主教费雷恩来王都」→「大主教马修斯来王都」" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 明确影月草与暮色之露的关系：影月草为原料，暮色之露为提炼毒药" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 扩充暮色之露描述：「数月才致命」补充为「数月乃至数年，剂量越低越难察觉」" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.4 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94215")
                hbox:
                    spacing 8
                    text "v3.4" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "剧情重复修复 & 体验优化" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.22" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 剧情修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "剧情逻辑修复" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复主教教堂场景中「西里尔」与王子老师重名造成玩家混淆的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复遗诏剧情在同一章中重复出现两次的问题（主教正式告白 & 醉酒忏悔）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 已知信息不再重复解释：若玩家已从其他途径得知遗诏真相，对话自动调整" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 体验优化
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "操作体验优化" size 18 color "#27ae60" font "msyh.ttf" bold True
                    null height 4
                    text "· 手机端快捷栏新增「快进」按钮，支持快速跳过已读剧情" size 14 color "#c8b890" font "msyh.ttf"

            null height 12

            ## ── v3.3 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94215")
                hbox:
                    spacing 8
                    text "v3.3" size 22 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
                    text "大规模Bug修复 & 平衡性调整" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                    text "2026.03.21" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## 崩溃/UI修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "崩溃与UI修复" size 18 color "#e74c3c" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复背包界面打开后返回游戏卡死/闪退的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复队伍管理界面关闭后游戏无响应的问题（tag menu冲突）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复商店界面关闭需要双击的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 背包/队伍/商店界面现在可以点击暗色遮罩区域直接关闭" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复第一章深化剧情结尾闪退崩溃的问题（属性引用错误）" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 剧情逻辑修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "剧情逻辑修复" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复第三章扩展剧情在危机高潮之后才播放，导致时间线错乱的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复第二章奥尔德里克勋章故事重复播放两次的问题（秘密揭示→徽章传承顺序颠倒）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复暗百合首领人设矛盾：统一为女性首领「影」，铁刺派艾德蒙改为分裂势力头目" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复深化仪式场景中暗百合首领性别与主线不一致的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复密道逻辑漏洞：前期选择不告诉任何人，后续不再无条件提及密道" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复已加入暗百合后仪式场景仍询问是否加入的矛盾" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 立绘修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "立绘显示修复" size 18 color "#9b59b6" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复结局中暗百合首领立绘因tag不匹配无法正常隐藏的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复多处角色立绘在同一位置重叠的问题（第四章王子/第五章艾琳娜/序章马库斯）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复NPC支线中奥尔德里克立绘闪烁及村长立绘残留的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复深化场景中hide对象错误导致艾琳娜立绘未正确隐藏的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复第五章王后立绘连续show两次导致闪烁的问题" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 平衡性
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "平衡性调整" size 18 color "#f39c12" font "msyh.ttf" bold True
                    null height 4
                    text "· 大幅调整属性分配：谋略(intrigue)不再独占大部分选项奖励" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 勇敢/果断的行动现在提升武力而非谋略" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 信任/联盟/感情类选项现在提升忠诚而非谋略" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 观察/学术/调查类选项现在提升声望而非谋略" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 信仰/道德/信念类选项现在提升信仰而非谋略" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 同一菜单的多个选项不再全部给予相同属性，鼓励多样化选择" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 削减序章中过高的单次属性增量（+10→+5）" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 其他
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "其他改进" size 18 color "#2ecc71" font "msyh.ttf" bold True
                    null height 4
                    text "· 收藏品系统现在读档重玩时也会显示提示（标注「已收集」）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 感谢TapTap社区玩家的详细反馈！" size 14 color "#d4a942" font "msyh.ttf"

            null height 16

            ## ── v3.2 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94210")
                hbox:
                    spacing 8
                    text "v3.2" size 22 color "#8a7e60" font "msyh.ttf" bold True yalign 0.5
                    text "剧情修正 & Bug修复版" size 16 color "#6a5e48" font "msyh.ttf" yalign 0.5
                    text "2026.03.20" size 13 color "#6a5e48" xalign 1.0 yalign 0.5

            ## Bug修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "Bug修复" size 18 color "#2ecc71" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复同伴管理界面选择/装备/解散操作后游戏卡死的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复决策日志不随存档保存，读档后显示错误记录的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复部分属性变化（幕间/NPC支线/治理）不显示通知弹窗的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复第二章扩展内容（领主会议）大部分场景没有背景音乐的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复平衡调试面板操作后界面卡死的问题" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 剧情修正
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "剧情修正" size 18 color "#3498db" font "msyh.ttf" bold True
                    null height 4
                    text "· 统一先王驾崩时间线（全部修正为二十年前）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 统一艾琳娜身世（没落贵族→侍女学院→间谍→双重间谍）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正管家奥尔德里克讲述先王之死时两段叙事自相矛盾的问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 统一管家服务年限（三十年）" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正遗诏伪造者身份：王后策划，大主教费雷恩执行" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正原始遗诏内容：指定主角父亲为唯一摄政者" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修正队长雷恩服务年限、格伦瓦德村人口、北境入侵时间线" size 14 color "#c8b890" font "msyh.ttf"

            null height 4

            ## 流程修复
            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152820")
                vbox:
                    spacing 6
                    text "流程修复" size 18 color "#e67e22" font "msyh.ttf" bold True
                    null height 4
                    text "· 修复第二章领主大会闭幕日在开幕前播放的时间线倒置问题" size 14 color "#c8b890" font "msyh.ttf"
                    text "· 修复第五章战争会议重复（相同情报简报讲两遍）的问题" size 14 color "#c8b890" font "msyh.ttf"

            null height 16

            ## ── v3.1 ──
            frame:
                xfill True
                xpadding 16
                ypadding 10
                background Solid("#d4a94210")
                hbox:
                    spacing 8
                    text "v3.1" size 22 color "#8a7e60" font "msyh.ttf" bold True yalign 0.5
                    text "最终定稿版" size 16 color "#6a5e48" font "msyh.ttf" yalign 0.5

            frame:
                xfill True
                xpadding 20
                ypadding 12
                background Solid("#1a152815")
                vbox:
                    spacing 6
                    text "· 五章完整剧情，35万字" size 14 color "#8a7e60" font "msyh.ttf"
                    text "· 六维属性系统 + 角色好感度" size 14 color "#8a7e60" font "msyh.ttf"
                    text "· 五个独特结局 + 隐藏结局" size 14 color "#8a7e60" font "msyh.ttf"
                    text "· NPC深度支线、同伴系统、制作系统、治理系统" size 14 color "#8a7e60" font "msyh.ttf"
                    text "· 画廊、音乐室、成就、章节选择" size 14 color "#8a7e60" font "msyh.ttf"
                    text "· New Game+ 与隐藏成就" size 14 color "#8a7e60" font "msyh.ttf"

            null height 16

            ## 底部
            frame:
                xalign 0.5
                xpadding 24
                ypadding 12
                background Solid("#1a152840")
                text "感谢每一位玩家的反馈，让权谋之庭变得更好" size 14 color "#8a7e60" font "msyh.ttf"
