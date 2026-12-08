# 茶姬易译 Chaji Yiyi

把电脑或麦克风声音转成实时翻译字幕。Live translated subtitles from computer or microphone audio.

茶姬易译基于开源项目 [Mimi](https://github.com/yuxino/mimi)（作者 yuxino）二次开发，遵循 MIT License，致谢见 `CREDITS.md`。

## 说明

- 主要面向 Windows 使用（Tauri 桌面端）。
- 本版本已停用原项目的自动更新服务，不会连接原作者的更新服务器；新版本请手动下载安装包替换。
- 使用云端语音/翻译服务需要你自己的服务商 API Key，费用由服务商收取。

## 构建（Windows）

需要 Node.js 22+ 与 Rust 工具链：

```powershell
npm install
npm run icons:generate
npm run tauri build
```

生成的安装包在 `src-tauri/target/release/bundle/` 下。
