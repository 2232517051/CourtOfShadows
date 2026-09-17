# 事件物品交接（2026-09-17）

修复 random_events 的物品效果逐件发放且忽略失败：流浪商人交易满包时先扣财富、部分物品丢失，结果仍称全部获得。现将物品交出/收取合成一次库存交换，成功后才应用属性、关系和标记。失败时保留选定的同一结果，不重新抽取成功率；玩家可整理行囊后重试或取消，取消不扣资源、不发奖励。

实际引擎 test_event_delivery 桌面/small 各2/2、4断言：满包、只腾一格仍不结算、腾两格整笔结算、取消；实际打开/关闭背包。test_item_gameplay 回归7/7。已查看错误交接界面截图；lint仅测试脚本不可达提示，立绘/旁白/canon扫描0，未新增show指令，diff check通过。

资源：复用既有深蓝灰面板与按钮、原事件背景/音乐，不新增场景人物、动画、语音或音效事件；无需新图片、ElevenLabs音效或Suno音乐。功能提示按用户全局文风由当前助手完成。

范围限于 random_events 的统一效果入口；give_item 等其他发放入口未在此提交修改。未发布。截图在任务 outputs/event-delivery，日志在 work/test_event_delivery*-runtime.txt。

## 交接UI第二版

用户拒绝纯文字弹框。重做为待收物品图卡、来源、容量进度、所缺格数和独立操作区。显示基于当前库存与实际效果计算，整理后立即刷新。复用订阅生成的 supplies-panel-v2 和绷带图集，新增订阅内置 image_gen 药草透明图（正式路径 game/images/battle/medicinal-herbs-v1.png）；不使用或覆盖未追踪的 images/items 临时图片。工具未返回确切型号，不冒称验证 GPT Image 2.5。提示词、源路径见 battle-ui-v1/delivery-v2.json。无新音效、配音或音乐需求。

桌面最终2/2、6断言通过，含实际缺两格/缺一格的计算；small 2/2通过（最终按钮下移前）。已查看真实渲染，修正重试按钮跨分隔线问题。lint仅测试不可达，canon/立绘/旁白扫描0，没有新增show。截图 outputs/event-delivery-v2/event-delivery-full.png。未发版。
