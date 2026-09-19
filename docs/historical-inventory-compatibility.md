# 历史二进制存档的物品验证

2026-09-19，基于 466ea0e。原存档只读，复制到任务隔离 savedir 后使用官方 Ren'Py 8.5.2 加载。

样本：用户目录 AppData/Roaming/RenPy/CourtOfShadows-save/auto-2-LT1.save。ZIP json 标记版本 3.9.3、运行时长约 1.53 秒。SHA256 为 7540D7A9E9E027113E0263D50837151B1D997A9BA9495FFD368913255AFB420A；测试前后原文件和隔离副本一致。不能确认它来自普通玩家流程，同目录其他样本含 synthetic_loaded_item，明确属于旧测试数据，因此这里只称历史二进制样本。

隔离副本命名 historical393-items-LT1.save。新增 test_historical_inventory 在不存在该样本时跳过，不将用户存档提交入库。首次尝试在 enabled 属性调用 can_load 时，解析阶段存档位置尚未初始化；现改为用例运行时检查。

实际加载得到铁剑、皮甲各 1，治疗药水、绷带各 2，装备槽为空。经过实际背包按钮装备铁剑与皮甲，补给数量保持原值；随后由测试标签调用正式 combat_with_preview，进入皮甲持剑的图像战斗。1 用例、5 条断言通过，已查看背包及战斗截图。

截图位于任务 outputs/historical-inventory，日志 work/test_historical_inventory-runtime.txt。这不是旧档原剧情接续通关，也没有证明所有历史版本兼容；不因同目录第三章样本含占位物品而改动正式迁移规则。原始 auto_ch-chapter3 样本 SHA256 为 BABCB9C2EC1A75FFFBAA85A2A98EFDA216CEBF2C420E7ED592D8BC9A13F8E7D3，其占位条目不能用于“所有物品都来自正式数据库”的断言。

资源检查：复用当前铁剑、皮甲、药水、绷带图标与战斗形象，没有新生图、音乐或音效。实际截图发现背包空装备槽仍显示剑、甲、饰文字，占位表现尚未与其他界面统一；未将这个现状写成视觉验收通过。没有新增剧情配音或字幕。未打包或发布。
