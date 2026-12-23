# Mitmora 插件仓库

这是 [Mitmora](https://github.com/nomukii/Mitmora) 的官方插件索引。应用可读取 [index.json](https://raw.githubusercontent.com/nomukii/Mitmora-Plugins/main/index.json)。

| 插件 | 安装包 |
| --- | --- |
| Sunset Dark Theme | [下载](packages/theme-sunset-1.0.1.mitmora-plugin?raw=true) |
| 日本語言語パック | [下载](packages/locale-ja-1.1.2.mitmora-plugin?raw=true) |
| Token Decoder | [下载](packages/token-decoder-1.0.1.mitmora-plugin?raw=true) |
| GraphQL | [下载](packages/graphql-1.0.1.mitmora-plugin?raw=true) |
| Redacted HAR Export | [下载](packages/redact-export-1.0.2.mitmora-plugin?raw=true) |
| Streams & LLM Viewer | [下载](packages/sse-viewer-1.0.2.mitmora-plugin?raw=true) |
| Flow Comparison | [下载](packages/flow-compare-1.0.0.mitmora-plugin?raw=true) |
| Code & Collection Export | [下载](packages/code-export-1.0.1.mitmora-plugin?raw=true) |
| CORS Unblocker | [下载](packages/cors-unblock-1.0.1.mitmora-plugin?raw=true) |
| Mock & Fault Lab | [下载](packages/mock-lab-1.0.0.mitmora-plugin?raw=true) |
| OpenAPI & Type Generator | [下载](packages/openapi-1.0.1.mitmora-plugin?raw=true) |
| Secret & Security Scanner | [下载](packages/secret-scanner-1.0.1.mitmora-plugin?raw=true) |
| Protobuf & Binary Decoder | [下载](packages/proto-decode-1.0.1.mitmora-plugin?raw=true) |
| Import from Other Tools | [下载](packages/importers-1.0.1.mitmora-plugin?raw=true) |
| MCP & JSON-RPC Inspector | [下载](packages/rpc-inspector-1.0.0.mitmora-plugin?raw=true) |
| Endpoint Profiler | [下载](packages/endpoint-profiler-1.0.1.mitmora-plugin?raw=true) |
| Auth Flow Tracer | [下载](packages/auth-tracer-1.0.1.mitmora-plugin?raw=true) |
| Traffic Alerts | [下载](packages/alert-notifier-1.0.1.mitmora-plugin?raw=true) |
| AI Triage Prompts | [下载](packages/ai-prompts-1.0.1.mitmora-plugin?raw=true) |
| Developer Themes | [下载](packages/themes-1.0.0.mitmora-plugin?raw=true) |
| 한국어 언어 팩 | [下载](packages/locale-ko-1.0.2.mitmora-plugin?raw=true) |
| 繁體中文語言套件 | [下载](packages/locale-zh-tw-1.0.2.mitmora-plugin?raw=true) |

Token Decoder、GraphQL、Redacted HAR Export、Streams & LLM Viewer 和 Flow Comparison 可在 Mitmora 1.0.2 或兼容的新版中使用；主题包和语言包可在任意版本使用；其余新插件需要 Mitmora 1.3.0 或更新版本。

> Redacted HAR Export 1.0.1 及更早版本不会遮盖 WebSocket 消息、`queryString` 里的 OAuth 授权码、二进制请求体、备注和较大的 JSON 正文。请升级到 1.0.2，并检查以前分享过的 HAR 文件。

插件含校验值，源码在 source 目录。可从应用的「插件」页导入安装包。

## 发布插件

在 Mitmora 源码仓库运行 `mitmora plugin pack <源码目录> <安装包路径>`，把安装包放入 packages，源码放入 source。然后在 index.json 中加一项，填写 `id`、`apiVersion` 和 `downloadUrl`，再运行 `python check.py --write`：名称、介绍、译名、版本、作者、权限和 SHA256 会自动补全。升级时使用新的版本文件名。

### 名称和介绍的翻译

翻译是可选的。没有翻译的插件，应用直接显示 `plugin.json` 里的 `name` 和 `description`。要让名称和介绍跟随界面语言，在插件里为每种语言加一个语言文件，并在 `plugin.json` 中声明：

```json
"extensions": {
  "mitmora.locale": [
    { "code": "zh-CN", "name": "简体中文", "resource": "locales/zh-CN.ftl" }
  ]
}
```

```ftl
plugin-name-io-github-you-tea = 泡茶计时
plugin-desc-io-github-you-tea = 三分钟后提醒你喝茶。
```

消息名是 `plugin-name-` 和 `plugin-desc-` 加上插件 ID，ID 里的点换成短横线。可以只翻译一部分语言，也可以只翻译名称，缺少的部分显示原文。`check.py --write` 会把译名写进索引的 `translations`，用户安装前就能看到。Mitmora 1.4.0 及更早版本会忽略这个字段。

### 更新和检查

应用只在版本号变大时提示更新。插件内容有任何改动都要升版本号，已发布的安装包不能修改。提交前运行 `python check.py --mitmora <Mitmora 源码目录>`，核对索引、安装包、源码目录与 Mitmora 仓库是否一致；CI 会做同样的检查，并每周运行一次。
