<h1 align="center">SandBase 模型与 API 目录 · Python、TypeScript 和 Go SDK</h1>

<p align="center">
  <a href="https://sandbaseai.github.io/cli/zh/catalog/">搜索模型和 API</a> ·
  <a href="https://sandbaseai.github.io/cli/zh/#install">安装 CLI</a> ·
  <a href="https://sandbaseai.github.io/cli/zh/#connect">连接客户端</a><br>
  <a href="sdk/python/">Python</a> ·
  <a href="sdk/typescript/">TypeScript</a> ·
  <a href="sdk/go/">Go</a> ·
  <a href="https://sandbaseai.github.io/cli/zh/sdk-offline/">离线试用</a>
</p>

<p align="center">
  用一个 API Key，通过 <a href="https://www.sandbase.ai">SandBase</a> 调用 AI 模型、数据 API 和沙箱。<br>
  <!-- counts:zh --><b>8,569 个模型和 API</b> · 891 个 AI 模型 · 7,678 个数据 API，来自 1,074 个平台<br><a href="https://sandbaseai.github.io/cli/zh/catalog/#filters=q=free+API"><b>每个组织每天 100 次免费数据 API 调用</b></a> · <b>沙箱免费</b> · <b>Agent 免费</b><!-- /counts:zh -->
</p>

<p align="center">
  <a href="https://www.sandbase.ai/console/keys"><b>获取 API Key</b></a> ·
  <a href="docs/INDEX.md">全部模型和 API</a> ·
  <a href="docs/platforms/README.md">按平台浏览</a> ·
  <a href="https://www.sandbase.ai/docs/zh-CN/">文档</a> ·
  <a href="README.md">English</a>
</p>

---

## 从这里开始

**在浏览器中预览接入命令** · [Codex](https://sandbaseai.github.io/cli/zh/?client=codex&runner=npx#connect) · [Claude Code](https://sandbaseai.github.io/cli/zh/?client=claude-code&runner=npx#connect) · [其他客户端](https://sandbaseai.github.io/cli/zh/?runner=npx#connect)

也可以用 Node.js 20+ 在终端预览。无需 API Key 或全局安装，首次运行可能下载 CLI。预览只显示连接和检查命令，不会修改客户端配置。

```sh
npx -y @sandbaseai/cli@latest catalog --client codex
```

<details>
<summary>Windows PowerShell · 无需全局安装，预览 Codex 接入</summary>

```powershell
npx.cmd -y @sandbaseai/cli@latest catalog --client codex
```

如果 PowerShell 拦截了 `npx.ps1`，请使用 `npx.cmd`。[检查 Node.js 和安装权限](https://sandbaseai.github.io/cli/zh/windows/?client=codex#try)

</details>

把 `codex` 换成客户端名称（如 `"Claude Code"`），或去掉 `--client codex` 列出全部客户端。准备好后，复制预览中的连接命令。

[单客户端接入](https://github.com/sandbaseai/cli/blob/main/handbook/first-client.zh-CN.md) · [查价与排障](https://github.com/sandbaseai/cli/blob/main/handbook/price-check.zh-CN.md)

**免费试用** · 使用 [DeepSeek 免费模型](https://sandbaseai.github.io/cli/zh/free-models/) 时，请保留模型 ID 末尾的 `:free`。使用数据 API 前，可[查看哪些接口共享组织的免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)。

| 使用方式 | 入口 |
|---|---|
| **按任务选择** | [媒体模型选型](docs/guides/media-selection.zh-CN.md) · [语义检索](docs/guides/semantic-search.zh-CN.md) |
| **在平台上使用** | [快速入门 · 网页操作](https://www.sandbase.ai/docs/zh-CN/getting-started/quickstart#use-on-website)，浏览模型或 API，填写输入并查看结果 |
| **通过 API 使用** | [快速入门 · API 调用](https://www.sandbase.ai/docs/zh-CN/getting-started/quickstart#call-api)，创建 Key，再选择 [Python SDK](sdk/python/README.md)、[TypeScript SDK](sdk/typescript/README.md) 或 [Go SDK](sdk/go/) |
| **通过 Agent 使用** | [快速入门 · AI 工具接入](https://www.sandbase.ai/docs/zh-CN/getting-started/quickstart#use-in-ai-tool)和 [CLI / MCP](https://github.com/sandbaseai/cli) |
| **为编程助手选择模型** | [浏览语言模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=llm) · [配置模型提供商](https://github.com/sandbaseai/cli/blob/main/README.zh-CN.md#将编程助手接入-sandbase-模型)。运行 `npx -y @sandbaseai/cli@latest llm opencode --dry-run` 预览配置，无需密钥，也不会修改文件。 |
| **连接 MCP 工具** | [全部客户端接入方式](https://sandbaseai.github.io/cli/zh/guides/) · [Codex](https://sandbaseai.github.io/cli/zh/guides/codex/) · [Claude Code](https://sandbaseai.github.io/cli/zh/guides/claude-code/) · [Cursor](https://sandbaseai.github.io/cli/zh/guides/cursor/) · [Gemini CLI](https://sandbaseai.github.io/cli/zh/guides/gemini-cli/) · [MiniMax Code](https://sandbaseai.github.io/cli/zh/guides/minimax-code/) · [OpenClaw](https://sandbaseai.github.io/cli/zh/guides/openclaw/) · [Hermes](https://sandbaseai.github.io/cli/zh/guides/hermes/) · [Rovo CLI](https://sandbaseai.github.io/cli/zh/guides/rovo/) |
| **CLI 安装失败** | [GitHub 下载超时、npm E404 或权限不足时的安装方法（macOS 和 Linux）](https://sandbaseai.github.io/cli/zh/#resume) · [Windows PowerShell 安装与权限排障](https://sandbaseai.github.io/cli/zh/windows/) |
| **无需密钥，离线测试 SDK** | [Python](https://sandbaseai.github.io/cli/zh/sdk-offline/#python) · [JavaScript](https://sandbaseai.github.io/cli/zh/sdk-offline/?lang=js#js) · [Go](https://sandbaseai.github.io/cli/zh/sdk-offline/?lang=go#go) |
| **密钥与额度** | [401 密钥错误](https://sandbaseai.github.io/cli/zh/api-key/#http-401) · [402 免费模型请求失败](https://sandbaseai.github.io/cli/zh/free-models/#http-402) · [查询 API 剩余次数和重置时间](https://sandbaseai.github.io/cli/zh/api-quota/#remaining) · [数据 API 503 排障](https://sandbaseai.github.io/cli/zh/api-quota/#http-503) |
| **免费聊天请求重试** | [429 请求限流](https://sandbaseai.github.io/cli/zh/free-models/#http-429) · [503 服务暂不可用](https://sandbaseai.github.io/cli/zh/free-models/#http-503) |
| **排查 SDK 错误（英文）** | [Python](sdk/python/README.md#diagnose-an-http-failure) · [TypeScript](sdk/typescript/README.md#diagnose-an-http-failure) · [Go](sdk/go/#diagnose-an-http-failure) |

这个仓库提供 SDK、示例和每日更新的 API 目录。安装与连接 AI 客户端请使用 CLI 仓库；工作流可参考 [Skills](https://www.sandbase.ai/skills)，网页实用工具见 [Tools](https://www.sandbase.ai/tools)。请先查看当前输入 Schema、价格和免费额度；执行示例可能使用账户余额。

### 不用 API Key，先试一次目录搜索

[在浏览器中搜索模型和 API](https://sandbaseai.github.io/cli/zh/catalog/)，按任务、厂商或 ID 筛选并比较价格快照。也可以打开本地 `catalog/index.json`，文件不会上传。 以下示例不会执行模型或数据 API。

- [比较 Qwen 费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=alibaba%2Fqwen3.7-flash&input=32000&output=1000#compare&filter=qwen)。把输入从 32,000 改为 31,999 个 token，查看跨档后的估算费用。
- [筛选支持视觉和函数调用的模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E8%A7%86%E8%A7%89+%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8&sort=input&limit=5)。按输入基础单价查看前 5 个结果，点击「调用示例」查看代码。
- 以图搜图时，[必应视觉搜索](docs/models/bing/reverse-image.md#call-it) 用 `image_url` 传图片链接，[Google 识图](docs/models/google/lens.md#call-it) 用 `url`。
- [查看 Exa Search 的必填参数](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=exa%2Fsearch)。展开「参数类型与查价命令」，点击「加载参数类型和限制」，确认 `query` 是必填字符串。

登录后可用 `sandbase inspect exa/search` 查实时价格，不会执行搜索。

试试[免费聊天模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=llm&free=1)或[网页搜索 API](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=web-search&type=api)。调整条件后，展开「生成筛选链接」即可分享。

也可以把搜索词换成 [必应以图搜图](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E5%BF%85%E5%BA%94%E4%BB%A5%E5%9B%BE%E6%90%9C%E5%9B%BE)、[谷歌识图](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E8%B0%B7%E6%AD%8C%E8%AF%86%E5%9B%BE)、[公众号文章搜索](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E6%90%9C%E7%B4%A2)、[视频号账号搜索](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E8%A7%86%E9%A2%91%E5%8F%B7%E8%B4%A6%E5%8F%B7%E6%90%9C%E7%B4%A2)、[视频号评论](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=%E8%A7%86%E9%A2%91%E5%8F%B7%E8%AF%84%E8%AE%BA)。点击链接可在线查看，离线查询可用 `--search "视频号评论"`。

首次使用可下载 [SandBase ZIP](https://github.com/sandbaseai/sandbase/archive/refs/heads/main.zip)，解压后在 `sandbase-main` 文件夹打开终端。已有本地仓库可跳过下载。

在仓库根目录用 Python 3.9 或更高版本运行以下命令。第一条查找 Exa 的网页搜索 API，第二条查看 exa/search 的参数与价格。两条命令都只读本地文件，无需联网，也不会产生费用。

**macOS / Linux**

```sh
python3 examples/python/import_catalog.py --search "网页搜索 exa" --limit 3
python3 examples/python/import_catalog.py --show exa/search
```

**Windows PowerShell（已安装 Python 启动器）**

```powershell
py -3 examples/python/import_catalog.py --search "网页搜索 exa" --limit 3
py -3 examples/python/import_catalog.py --show exa/search
```

搜索结果应包含 `exa/search`，详情末尾应显示 `Required inputs: query`。在第二条命令末尾加上 `--field numResults`，即可查看返回条数的默认值和允许范围。

`--show` 会列出 ID、调用模式、接口、快照价格和参数，星号标记必填项。登录后运行 `sandbase inspect exa/search` 即可[查看实时价格](https://sandbaseai.github.io/cli/zh/#inspect)，也可以用 [Python SDK 验证密钥](sdk/python/README.md)。

可用中文任务词查找模型，也可加上厂商名，例如 `--search "文生图 alibaba"`。支持文生图、图生图、图片编辑、文生视频、图生视频、语音识别、语音合成、音乐生成和网页搜索。用 `--list-tasks` 查看完整列表。精确的模型 ID 和展示名优先，其次是任务标签。

[按索引读取完整记录](docs/guides/offline-catalog.zh-CN.md)时，请使用 `record` 路径。调用 API 时保留原始 `name`，包括 `:free` 后缀。

用 `python3 examples/python/import_catalog.py --search 免费模型` 只列出以 `:free` 结尾的模型。搜索 `--search "免费聊天 deepseek"` 可进一步限定任务和厂商。调用前请核对实时价格和账户资格。

[检查 DeepSeek 免费模型的聊天请求](docs/guides/free-chat.zh-CN.md)，区分 HTTP 402、429、503 和流式响应中断。用 `python3 examples/python/check_free_chat.py` 可先离线预览，只有添加 `--send` 才会发送请求。

运行异步任务时，[curl 示例](examples/curl/run.sh) 会打印任务 ID。连接中断后，用 `./examples/curl/run.sh --resume RUN_ID` 查询原任务，避免重新提交和重复计费。

## 在 Bash 或 Zsh 中设置 API 密钥

使用 Windows？请按 [PowerShell 密钥设置与检查指南](https://sandbaseai.github.io/cli/zh/api-key/#powershell) 操作。下方命令仅适用于 Bash 和 Zsh。

先单独运行下面这行命令，再按提示粘贴[密钥](https://www.sandbase.ai/console/keys)并回车。输入时不显示字符。请在同一终端运行后续示例。

```bash
printf 'SandBase API key: ' >&2 && IFS= read -rs SANDBASE_API_KEY && printf '\n' >&2 && export SANDBASE_API_KEY
```

遇到 HTTP 401 时，[检查密钥来源](https://sandbaseai.github.io/cli/zh/api-key/#source)。

## 一次调用，拥有你的个人 Agent

创建一个 Agent，交给它任务，拿到结果。每个 Agent 都能在自己的沙箱里搜索目录中的 <!-- n:total -->8,569<!-- /n:total --> 个模型和 API，自主调用已上线的工具。Agent 和沙箱免费，只为 Agent 用到的模型和 API 付费。

先[安装 Python SDK](sdk/python/README.md)（Python 3.9+），再在同一终端设置 `SANDBASE_API_KEY`（[Bash / Zsh](https://sandbaseai.github.io/cli/zh/api-key/#shell) · [PowerShell](https://sandbaseai.github.io/cli/zh/api-key/#powershell)）。

```python
from sandbase import SandBase

sb = SandBase()  # 读取 SANDBASE_API_KEY

agent = sb.create_agent(
    "deepseek/deepseek-v4-flash",
    instructions="你是我的研究助理，需要实时数据时使用 SandBase 工具。",
)
print("Agent ID:", agent["id"], flush=True)

reply = sb.run_agent(agent["id"], "今天 X 上大家怎么讨论 AI Agent？")
print(reply["output"])
```

每次运行完整示例都会新建 Agent。要复用它，保留初始化代码，跳过创建步骤，在 `sb.run_agent` 中把 `agent["id"]` 换成上次输出的 ID 字符串。每次调用都会开启新会话。

Agent 可以发现 X API、读取输入 Schema 和价格，并调用它来生成带来源链接的回答。结果和完成时间取决于所选模型与上游服务。

新建的 Agent 默认自带 SandBase 工具（discover、inspect、run），不需要配置。如果自己设置 `mcp_connections`，这个列表会替换默认值：要保留 SandBase 工具，就把 `{"connection_id": "builtin:sandbase", "server_label": "sandbase_builtin"}` 一起写进去；只想要纯对话、不带工具，就传 `[]`。

要继续同一段对话，请将**会话 ID** 传给 `sb.send(reply["session_id"], "...")`。保存这个 ID，稍后就能继续对话。查看运行状态或排查失败原因，请参阅[会话指南](https://www.sandbase.ai/docs/zh-CN/agents/sessions#status-and-failures)。

也可以把 Agent 部署成 HTTP Service（`sb.invoke_service(...)`）或设置定时任务。TypeScript 和 Go 分别提供 `runAgent` 和 `RunAgent`。使用 OpenAI 官方 SDK 时，请参考 [Python 示例](examples/agents/python/openai_agents.py)。

| | 你的 Agent 得到什么 | 价格 |
|---|---|---|
| 🧰 **工具箱** | <!-- n:total -->8,569<!-- /n:total --> 模型和 API：LLM、图像、视频、音频，以及 <!-- n:platforms -->1,074<!-- /n:platforms --> 平台的社媒、搜索、SEO、电商、金融数据 | 按量付费 · **每天 100 次免费 API 调用** |
| 📦 **工作环境** | 隔离沙箱，可以运行代码、执行命令、读写文件，兼容 E2B SDK | **免费** |
| 🤖 **任务** | 基于 OpenAgentCore 运行时的 Session、HTTP Service、定时任务，通过 OpenAI Agents API 调用 | **免费** |

## 选择你的场景

| 你是 | 从这里开始 |
|---|---|
| **打造个人 Agent** | 上面的示例 |
| **在应用里直接调用模型或 API** | 下面的「快速开始」，以及 [Python SDK](sdk/python/README.md) · [TypeScript SDK](sdk/typescript/README.md) · [Go SDK](sdk/go/) 客户端 |
| **运营中转平台或网关**（new-api、one-api、LiteLLM） | [中转接入指南](docs/guides/relay-platforms.md)（英文）和可直接导入的[价格文件](exports/) |
| **使用 AI 编程工具**（Claude Code、Codex、Cursor） | 使用 Node.js 20 或更高版本[安装 CLI](https://sandbaseai.github.io/cli/zh/#install)，再选择要连接的客户端 · [Claude Code](https://sandbaseai.github.io/cli/zh/guides/claude-code/) · [Codex](https://sandbaseai.github.io/cli/zh/guides/codex/) · [Cursor](https://sandbaseai.github.io/cli/zh/guides/cursor/) |
| **API 提供方** | 通过 PR [接入你的 API](integrations/README.md) |

## 快速开始

先[预览 Exa 搜索参数](https://sandbaseai.github.io/cli/zh/?model=exa%2Fsearch#preview)，无需密钥。要实际搜索，请[设置密钥](#在-bash-或-zsh-中设置-api-密钥)，再从 curl 和 Python 中选一种。

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "exa/search", "query": "AI agents"}'
```

安装 Python 客户端：

```bash
pip install "git+https://github.com/sandbaseai/sandbase#subdirectory=sdk/python"
```

```python
from sandbase import SandBase

sb = SandBase()
print(sb.run("exa/search", query="AI agents"))
```

**可选：生成视频。** 单独运行会提交视频任务，可能产生费用。

```python
from sandbase import SandBase

sb = SandBase()
result = sb.run(
    "bytedance/seedance/2.5/text-to-video",
    prompt="a cat surfing",
    duration=4,
)
print(result)
```

TypeScript 和 Go 的用法一样，见 [`sdk/typescript`](sdk/typescript) 和 [`sdk/go`](sdk/go)。调用 LLM 时直接用 OpenAI 官方 SDK，把 `base_url` 设为 `https://api.sandbase.ai/v1` 即可。

## 包含哪些

<!-- inside:zh -->
891 个 AI 模型 · 7,678 个数据 API · 2027-01-02 UTC · 含 2 条即将上线的记录

| 类别 | 数量 | 模型类型或代表平台 |
|---|---:|---|
| **AI 模型** | 891 | [语言模型 135](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=llm)、[视频 327](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=video)、[图像 256](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=image)、[音频 171](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=audio)、[嵌入 2](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=embedding) |
| [社媒与内容](docs/platforms/README.md#category-social) | 2,270 | [Douyin](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Douyin%22&type=api)、[TikTok](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22TikTok%22&type=api)、[Instagram](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Instagram%22&type=api) |
| [搜索、SEO 与网页数据](docs/platforms/README.md#category-search) | 666 | [DataForSEO](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22DataForSEO%22&type=api)、[Google](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Google%22&type=api)、[Ahrefs](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Ahrefs%22&type=api) |
| [电商、应用与点评](docs/platforms/README.md#category-commerce) | 1,045 | [1688](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%221688%22&type=api)、[Amazon](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Amazon%22&type=api)、[Channel3](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Channel3%22&type=api) |
| [金融、加密与市场](docs/platforms/README.md#category-finance) | 845 | [Polymarket](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Polymarket%22&type=api)、[Crypto Market](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Crypto%20Market%22&type=api)、[FRED](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22FRED%22&type=api) |
| [公司、人物与招聘](docs/platforms/README.md#category-business) | 259 | [SEC EDGAR](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22SEC%20EDGAR%22&type=api)、[ATS Job Boards](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22ATS%20Job%20Boards%22&type=api)、[Companies House](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Companies%20House%22&type=api) |
| [出行、天气与本地信息](docs/platforms/README.md#category-local) | 548 | [Natural Hazards](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Natural%20Hazards%22&type=api)、[Eventbrite](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Eventbrite%22&type=api)、[Google Maps](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Google%20Maps%22&type=api) |
| [公共记录、健康与研究](docs/platforms/README.md#category-public) | 1,117 | [FDA](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22FDA%22&type=api)、[Government Contracts](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Government%20Contracts%22&type=api)、[Vehicle Data](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Vehicle%20Data%22&type=api) |
| [开发工具与 AI 资源](docs/platforms/README.md#category-developer) | 533 | [Notion](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Notion%22&type=api)、[Railway](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Railway%22&type=api)、[xAI](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22xAI%22&type=api) |
| [体育与电竞](docs/platforms/README.md#category-sports) | 183 | [Cito](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Cito%22&type=api)、[ESPN](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22ESPN%22&type=api)、[Sleeper](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Sleeper%22&type=api) |
| [其他数据 API](docs/platforms/README.md#category-more) | 212 | [World Bank](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22World%20Bank%22&type=api)、[Visor](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Visor%22&type=api)、[Environment and Climate Change](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=platform%3A%22Environment%20and%20Climate%20Change%22&type=api) |
<!-- /inside:zh -->

[查看全部模型和 API](docs/INDEX.md) · [按平台浏览](docs/platforms/README.md)

<details>
<summary>常用平台文档</summary>

[抖音](docs/platforms/douyin.md) · [小红书](docs/platforms/xiaohongshu.md) · [TikTok](docs/platforms/tiktok.md) · [Instagram](docs/platforms/instagram.md) · [YouTube](docs/platforms/youtube.md) · [微博](docs/platforms/weibo.md) · [知乎](docs/platforms/zhihu.md) · [B 站](docs/platforms/bilibili.md) · [OpenAI](docs/platforms/openai.md) · [可灵](docs/platforms/kwaivgi.md)

</details>

## 沙箱

沙箱免费，兼容 E2B 协议。继续用 E2B 官方 SDK，把它指向 SandBase 就行：

```python
# pip install e2b
import os
from e2b import Sandbox

os.environ["E2B_API_KEY"] = os.environ["SANDBASE_API_KEY"]
os.environ["E2B_API_URL"] = "https://sandbox.sandbase.ai"
os.environ["E2B_DOMAIN"] = "sandbox.sandbase.ai"

sbx = Sandbox.create("tpl_...", timeout=120)  # 模板 ID 见 catalog/sandbox.json
print(sbx.commands.run("python3 -c 'print(40 + 2)'").stdout)
sbx.kill()
```

## Agent

Agent 免费，Agent 调用的模型和 API 照常计费。

```python
agent = sb.create_agent(
    "deepseek/deepseek-v4-flash",
    instructions="用一句话回答。",
)

reply = sb.run_agent(agent["id"], "2+2 等于几？")
print(reply["output"])

# 在同一个 Session 里追问
sb.send(reply["session_id"], "再乘以 10？")
```

也可以直接用 OpenAI 官方 SDK 的 `client.beta.agents`，示例见 [`examples/agents`](examples/agents)。

## 价格

- **免费**：沙箱、Agent，以及每个组织每天 100 次数据 API 调用（UTC 0 点重置）。
- **按量付费**：其他调用都按目录里的美元标价计费，调用失败不收费。
- **调用前算价格**：价格随参数变化的模型，附有 `price_examples` 价格表。例如 gpt-image-2.5-flare 分 15 档，从 $0.01 到 $1。
- **查实际费用**：用 `sb.cost(id)` 查询某次调用的实际扣费。目录每天刷新，`git log -p catalog/` 可以看到每一次改价。

## 接入你的 API

API 提供方可以在 [`integrations/`](integrations/README.md) 下提交 PR 申请接入。CI 会自动校验，维护者审核通过后自动上线，上线后所有 SandBase key 都能调用。Issue 和 PR 请使用英文。

<details>
<summary><b>常见问题</b></summary>

- **兼容 OpenAI 吗？** 兼容。Chat Completions、Responses 和 Agents API 都可以直接用 OpenAI 官方 SDK，Anthropic 和 Gemini 格式也支持。
- **E2B 代码能直接用吗？** 能，只需要改三个环境变量。
- **怎么调用抖音、小红书、TikTok、YouTube 的数据？** 在[平台页](docs/platforms/README.md)找到对应接口，用 `POST /v1/run` 加上它的 `model` 名称调用，不需要分别注册这些平台的账号。
- **AI 编程工具能用吗？** 能。[SandBase CLI / MCP](https://github.com/sandbaseai/cli) 支持 Claude Code、Codex、Cursor 等客户端。[选择客户端，查看对应安装命令](https://sandbaseai.github.io/cli/zh/#install)。
</details>

需要新模型或 API？可以[提交需求](https://github.com/sandbaseai/sandbase/issues/new?template=capability-request.yml)。发现字段、示例或价格有误，请[反馈目录问题](https://github.com/sandbaseai/sandbase/issues/new?template=catalog-issue.yml)。请用英文填写，移除密钥、完整请求头和个人信息。

代码采用 [Apache-2.0](LICENSE) 许可。目录数据的使用说明见 [NOTICE.md](NOTICE.md)。如果这个项目对你有帮助，欢迎点个 ⭐。
