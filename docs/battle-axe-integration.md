# 战斧接入记录（2026-09-18）

战斧加入现有出发整备商店，价格35，沿用数据库伤害12、命中-5、破甲10。购买后可从行囊装备，进入已接入的剧情战斗，战中换武器同步属性和人物形象；普通攻击显示“劈砍”，动作及反馈使用战斧图标。演练装备列表同样可选择战斧。

新增8张完整人物PNG：布衣、棉甲、皮甲、锁子甲，各含普通和疤痕版本。来源见 battle-axe-assets.json。使用此前用户授权的订阅内置 image_gen，接口不提供可核验型号，不宣称已确认GPT Image 2.5。实测透明RGBA，1254×1254；已检查引擎八图展示和小屏战斗截图。

生成提示（普通版；皮甲首稿同义细化了右手持握和禁止残留锤头）：

Use case: precise-object-edit. Edit target image 1 only. Preserve exact man identity, clothing, expression, full body pose, framing, painterly style and all equipment except the hammer. Replace hammer with a practical single-edged medieval battle axe matching image 2's broad iron blade and leather-bound wooden shaft. Axe held securely in his right fist (viewer-left waist), axe head upper-right, cutting edge facing right towards opponent, open left hand safely below and away from blade. No hammer remains. Preserve actual transparent alpha background. Whole boots and head visible, no backdrop, no extra limbs, no shield. Square full-body game sprite.

普通参考为相应护甲 ironhammer 完整立绘和 images/items/battle_axe.png。疤痕版参考对应新战斧立绘及 loadouts_scarred/leather-ironhammer.png，仅增加后者的已愈合脸颊疤痕，保留服装、武器、姿势、比例与透明背景，不增加血迹。

资源检查：复用原剧情战斗背景、配乐与impact/miss/parry音效（文件已核实）；斧击属于既有兵器交锋，不新增剧情或专属音乐。UI复用现有战斧物品插画；无新增配音、限时字幕。美术为本次实际缺口，已补齐并落入game/images/battle。

验证：test_battle_axe 桌面、小屏各2用例6断言通过，涵盖购买扣款、装备退回旧武器、攻击、切换武器、破甲和命中刷新、疤痕路径及资产矩阵。test_captain_support 5用例17断言通过。其不支持装备的测试改用仍不支持的行刑之斧，保留原测试目的。立绘/旁白/canon扫描均零；lint仅测试入口不可达提示，字体检查零缺字。第一次字体检查与运行中测试争用文件失败，待测试退出后重新执行成功。没有据此声称全剧情或全部武器完成；尚未发布。
