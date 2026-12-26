<p align="center">
  <a href="https://www.sandbase.ai"><img src=".github/social-preview.png" alt="SandBase：一个 Key 用上模型、数据 API、沙箱和 Agent" width="100%"></a>
</p>

<p align="center">
  <b>一个 API Key，打造你的个人 Agent。</b>
</p>

<p align="center">
  <!-- counts:zh --><b>3,900+ 个模型和 API</b> · 850+ 个 AI 模型 · 3,000+ 个数据 API，来自 250+ 个平台<br><b>每天 100 次免费 API 调用</b> · <b>沙箱免费</b> · <b>Agent 免费</b><!-- /counts:zh -->
</p>

<p align="center">
  <a href="https://www.sandbase.ai/console"><b>获取 API Key</b></a> ·
  <a href="docs/INDEX.md">全部模型和 API</a> ·
  <a href="docs/platforms/README.md">按平台浏览</a> ·
  <a href="https://www.sandbase.ai/docs/">文档</a> ·
  <a href="README.md">English</a>
</p>

---

## 从这里开始

| 使用方式 | 入口 |
|---|---|
| **在平台上使用** | [Quick Start：网页操作](https://www.sandbase.ai/docs/getting-started/quickstart#use-on-website)，浏览模型或 API，填写输入并查看结果 |
| **通过 API 使用** | [Quick Start：API 调用](https://www.sandbase.ai/docs/getting-started/quickstart#call-api)，创建 Key，再选择 [Python SDK](sdk/python/README.md)、[TypeScript SDK](sdk/typescript/README.md) 或 [Go SDK](sdk/go/README.md) |
| **通过 Agent 使用** | [Quick Start：AI 工具接入](https://www.sandbase.ai/docs/getting-started/quickstart#use-in-ai-tool)和 [CLI / MCP](https://github.com/sandbaseai/cli) |

这个仓库提供 SDK、示例和每日更新的 API 目录。安装与连接 AI 客户端请使用 CLI 仓库；工作流可参考 [Skills](https://www.sandbase.ai/skills)，网页实用工具见 [Tools](https://www.sandbase.ai/tools)。请先查看当前输入 Schema、价格和免费额度；执行示例可能使用账户余额。

### 不用 API Key，先试一次目录搜索

在仓库根目录用 Python 3.9 或更高版本运行以下命令。第一条列出三个网页搜索 API，第二条查看其中一个。两条命令都只读本地文件，无需联网，也不会产生费用。

```sh
python3 examples/python/import_catalog.py --search "web search" --limit 3
python3 examples/python/import_catalog.py --show exa/search
```

查找网页搜索 API 时，可输入英文展示名 `--search "Exa Search"`，完全匹配的结果会排在最前。也可按任意顺序组合英文关键词。用结果中的 ID 运行 `--show`。

[按索引读取完整记录](docs/guides/offline-catalog.md)时，请使用 `record` 路径。调用 API 时保留原始 `name`，包括 `:free` 后缀。

[检查 DeepSeek 免费模型的聊天请求](docs/guides/free-chat.md)，区分 HTTP 402、429、503 和流式响应中断。用 `python3 examples/python/check_free_chat.py` 可先离线预览，只有添加 `--send` 才会发送请求。

输出包括 ID、调用模式、接口、价格和参数，星号标记必填项。目录是定期更新的快照，调用前可用 [CLI 查询实时价格](https://github.com/sandbaseai/cli#install-upgrade-and-troubleshoot)，或用 [Python SDK 验证密钥](sdk/python/README.md)。

运行异步任务时，[curl 示例](examples/curl/run.sh) 会打印任务 ID。连接中断后，用 `./examples/curl/run.sh --resume RUN_ID` 查询原任务，避免重新提交和重复计费。

## 一次调用，拥有你的个人 Agent

创建一个 Agent，交给它任务，拿到结果。每个 Agent 都能自己找到并调用 SandBase 上的 <!-- n:total -->3,900+<!-- /n:total --> 模型和 API，在自己的沙箱里干活。Agent 和沙箱免费，只为 Agent 用到的模型和 API 付费。

```python
# pip install "git+https://github.com/sandbaseai/sandbase#subdirectory=sdk/python"
from sandbase import SandBase

sb = SandBase()  # 读取 SANDBASE_API_KEY

agent = sb.create_agent(
    "deepseek/deepseek-v4-flash",
    instructions="你是我的研究助理，需要实时数据时使用 SandBase 工具。",
)

reply = sb.run_agent(agent["id"], "今天 X 上大家怎么讨论 AI Agent？")
print(reply["output"])
```

Agent 可以发现 X API、读取输入 Schema 和价格，并调用它来生成带来源链接的回答。结果和完成时间取决于所选模型与上游服务。

新建的 Agent 默认自带 SandBase 工具（discover、inspect、run），不需要配置。如果自己设置 `mcp_connections`，这个列表会替换默认值：要保留 SandBase 工具，就把 `{"connection_id": "builtin:sandbase", "server_label": "sandbase_builtin"}` 一起写进去；只想要纯对话、不带工具，就传 `[]`。

用 `sb.send(reply["session_id"], "...")` 继续对话。调好之后可以部署成 HTTP Service 或定时任务。Agent 兼容 OpenAI Agents API，也可以直接用 OpenAI 官方 SDK。

| | 你的 Agent 得到什么 | 价格 |
|---|---|---|
| 🧰 **工具箱** | <!-- n:total -->3,900+<!-- /n:total --> 模型和 API：LLM、图像、视频、音频，以及 <!-- n:platforms -->250+<!-- /n:platforms --> 平台的社媒、搜索、SEO、电商、金融数据 | 按量付费 · **每天 100 次免费 API 调用** |
| 📦 **工作环境** | 隔离沙箱，可以运行代码、执行命令、读写文件，兼容 E2B SDK | **免费** |
| 🤖 **任务** | 基于 OpenAgentCore 运行时的 Session、HTTP Service、定时任务，通过 OpenAI Agents API 调用 | **免费** |

## 选择你的场景

| 你是 | 从这里开始 |
|---|---|
| **打造个人 Agent** | 上面的示例 |
| **在应用里直接调用模型或 API** | 下面的「快速开始」，以及 [Python SDK](sdk/python/README.md) · [TypeScript SDK](sdk/typescript/README.md) · [Go SDK](sdk/go/README.md) 客户端 |
| **运营中转平台或网关**（new-api、one-api、LiteLLM） | [中转接入指南](docs/guides/relay-platforms.md)（英文）和可直接导入的[价格文件](exports/) |
| **使用 AI 编程工具**（Claude Code、Codex、Cursor） | [SandBase CLI / MCP](https://github.com/sandbaseai/cli) |
| **API 提供方** | 通过 PR [接入你的 API](integrations/README.md) |

## 快速开始

在 [sandbase.ai/console](https://www.sandbase.ai/console) 获取 key 后，就可以调用任意模型或 API：

```bash
export SANDBASE_API_KEY=sk-...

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

# 数据 API（同步）
sb.run("exa/search", query="AI agents")

# 视频模型（异步，run() 会自动等待结果）
sb.run(
    "bytedance/seedance/2.5/text-to-video",
    prompt="a cat surfing",
    duration=4,
)
```

TypeScript 和 Go 的用法一样，见 [`sdk/typescript`](sdk/typescript) 和 [`sdk/go`](sdk/go)。调用 LLM 时直接用 OpenAI 官方 SDK，把 `base_url` 设为 `https://api.sandbase.ai/v1` 即可。

## 包含哪些

<!-- inside:zh -->
| | 数量 | 包括 |
|---|---|---|
| **AI 模型** | 850+ | LLM 100+、视频 300+、图像 250+、音频 150+：Alibaba, Google, Kling, ByteDance, PixVerse, Meshy, MiniMax, OpenAI 等 |
| 社媒与内容 | 1,200+ | Douyin, TikTok, Instagram, Xiaohongshu, Weibo, YouTube, Zhihu, Bilibili, Kuaishou, LinkedIn 等 |
| 搜索、SEO 与网页数据 | 300+ | DataForSEO, Ahrefs, Google, Semrush, Firecrawl, Baidu, Brave, Bing, DuckDuckGo, Similarweb 等 |
| 电商、应用与点评 | 250+ | 1688, Amazon, Best Buy, Epic Games Store, H&M, Channel3, GetApp, Temu, Etsy, Taobao 等 |
| 金融、加密与市场 | 200+ | Polymarket, FRED, Financial Datasets, CoinGecko, Nasdaq, MarketBeat, XE, Eastmoney, SECForm4, X-Rates 等 |
| 公司、人物与招聘 | 100+ | SEC EDGAR, Tendata, Web3.career, Akta, Apollo, Levels.fyi, Glassdoor, Y Combinator, Wellfound, Crunchbase 等 |
| 出行、本地生活与天气 | 70+ | AAA, Open-Meteo, Google Maps, Yellow Pages, Google Hotels, Google Flights, IQAir, AccuWeather, Tripadvisor, Yelp 等 |
| 更多 | 750+ | Particle, Influencers.club, ScrapeCreators, Fiscal.ai, FDA, ESPN, Companies House, Upspring, US Census Bureau, Hyperliquid 等 |
<!-- /inside:zh -->

每个模型和 API 都有一页文档，写明 schema、价格，并附四种语言的示例。完整列表见[全部模型和 API](docs/INDEX.md)，也可以[按平台浏览](docs/platforms/README.md)：[抖音](docs/platforms/douyin.md) · [小红书](docs/platforms/xiaohongshu.md) · [TikTok](docs/platforms/tiktok.md) · [Instagram](docs/platforms/instagram.md) · [YouTube](docs/platforms/youtube.md) · [微博](docs/platforms/weibo.md) · [知乎](docs/platforms/zhihu.md) · [B 站](docs/platforms/bilibili.md) · [OpenAI](docs/platforms/openai.md) · [可灵](docs/platforms/kwaivgi.md)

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
- **AI 编程工具能用吗？** 能。[SandBase CLI / MCP](https://github.com/sandbaseai/cli) 支持 Claude Code、Codex、Cursor 等 25 个客户端。
</details>

代码采用 [Apache-2.0](LICENSE) 许可。目录数据的使用说明见 [NOTICE.md](NOTICE.md)。如果这个项目对你有帮助，欢迎点个 ⭐。
