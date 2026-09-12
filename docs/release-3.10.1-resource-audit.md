# 3.10.1 资源检查

- 范围：王廷侍从教育、信任提示、北境自立尾声。本轮实际查看礼拜堂、村庄、议事厅和大厅背景，核对剧情中的资源引用。
- 插画：本轮无需新增。church_interior 用于礼拜堂教学，council_hall 用于议会，village 为村庄远景。自立尾声已移除与各营代表春阅不符的大规模冬季骑兵图。界碑由旁白呈现，当前镜头不做碑面近景。未调用图像模型。
- 音效：本轮无需新增专用音效；回顾战事不在画面中实际演出，不叠战斗音效。核账是轻量旁白段落，不机械给每句加翻纸声。
- 音乐：复用序章 main_theme.ogg 和自立尾声 throne.ogg，文件存在，场景语境延续。无需新曲，因此不要求用户生成 Suno 音乐。
- 配音：发现序章三句中第二句因旧教育设定停播。已将三句统一用 ElevenLabs API、George、eleven_flash_v2_5 重新录制英文，翻译来自 Opus 4.6。旧音色ID无法确认，没有宣称精准复刻；统一整组三句保持内部一致。
- 配音检查：三段MP3可解析，时长约5.43/10.58/5.25秒；恢复中间 voice 指令。已通过真实 RenPy 三句连播、语音等待、字幕显示与进入少年篇的自动化验证，未声称人工试听或手机真机测试。
- UI：没有新增交互，不需要新增UI美术；更新日志沿用原界面。
- 资源工具偏好：图像 GPT Image 2.5 订阅额度；音效 ElevenLabs API；音乐由助手提供 Suno 提示词、用户生成。已同步本机 Claude/Codex 全局指引。


## Offline save correction (2026-09-12)

- Rejection V-20260911-1 / audit 958111 identifies save upload networking.
- The rejected APK lacked INTERNET permission, but RenPy sync remained enabled and the game exposed upload/download actions. Disable config.has_sync and remove both actions. The engine upload/download guards now return before UI or requests.
- Add an explicit INTERNET manifest merger removal to the versioned Android overlay; reapply before building. Final APK 1789175976 contains no INTERNET or ACCESS_NETWORK_STATE permission.
- Resources: no narrative, location, voice, music or sound cue changes. Reuse the existing save/load menu background, slots and fonts. No new illustration, SFX, music or narration needed.
- Opus 4.6 generated the one-line functional changelog using the global writing guide. No narration accompanies the changelog, so no subtitle timing changes are needed.
- Verification: 235 unit tests; RenPy offline sync guard and save/load/changelog rendering; local save/load restores pending estate order and wealth; portrait/overlap/canon scans zero; lint only existing unreachable test statements; font coverage unchanged. Screenshots and logs in the release workspace outputs/work directories.
