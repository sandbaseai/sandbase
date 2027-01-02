<h1 align="center">SandBase model and API catalog · Python, TypeScript and Go SDKs</h1>

<p align="center">
  <a href="https://sandbaseai.github.io/cli/catalog/">Search catalog</a> ·
  <a href="https://sandbaseai.github.io/cli/#install">Install CLI</a> ·
  <a href="https://sandbaseai.github.io/cli/#connect">Set up MCP</a><br>
  <a href="sdk/python/">Python</a> ·
  <a href="sdk/typescript/">TypeScript</a> ·
  <a href="sdk/go/">Go</a> ·
  <a href="https://sandbaseai.github.io/cli/sdk-offline/">Test offline</a>
</p>

<p align="center">
  <a href="https://www.sandbase.ai">SandBase</a> brings AI models, data APIs and sandboxes together under one API key.<br>
  <!-- counts:en --><b>8,569 models &amp; APIs</b> · 891 AI models · 7,678 data APIs from 1,074 platforms<br><a href="https://sandbaseai.github.io/cli/catalog/#filters=q=free+API"><b>100 free data API calls/day per organization</b></a> · <b>Free sandboxes</b> · <b>Free agents</b><!-- /counts:en -->
</p>

<p align="center">
  <a href="https://github.com/sandbaseai/sandbase/actions/workflows/ci.yml"><img src="https://github.com/sandbaseai/sandbase/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/sandbaseai/sandbase/actions/workflows/refresh.yml"><img src="https://github.com/sandbaseai/sandbase/actions/workflows/refresh.yml/badge.svg" alt="Catalog refreshed daily"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="Apache-2.0"></a>
  <a href="https://github.com/sandbaseai/sandbase/stargazers"><img src="https://img.shields.io/github/stars/sandbaseai/sandbase?style=social" alt="Stars"></a>
</p>

<p align="center">
  <a href="https://www.sandbase.ai/console/keys"><b>Get an API key</b></a> ·
  <a href="docs/INDEX.md">All models &amp; APIs</a> ·
  <a href="docs/platforms/README.md">By platform</a> ·
  <a href="https://www.sandbase.ai/docs/">Docs</a> ·
  <a href="README.zh-CN.md">中文</a>
</p>

---

## Start here

**Preview setup commands in your browser** · [Codex](https://sandbaseai.github.io/cli/?client=codex&runner=npx#connect) · [Claude Code](https://sandbaseai.github.io/cli/?client=claude-code&runner=npx#connect) · [Other clients](https://sandbaseai.github.io/cli/?runner=npx#connect)

To preview in a terminal, use Node.js 20+. No API key or global install is required. The first run may download the CLI. The preview shows connection and diagnostic commands without changing your client configuration.

```sh
npx -y @sandbaseai/cli@latest catalog --client codex
```

<details>
<summary>Windows PowerShell · Preview Codex setup without a global install</summary>

```powershell
npx.cmd -y @sandbaseai/cli@latest catalog --client codex
```

If PowerShell blocks `npx.ps1`, use `npx.cmd`. [Check Node.js and installation permissions](https://sandbaseai.github.io/cli/windows/?client=codex#try)

</details>

Replace `codex` with a name like `"Claude Code"`, or omit `--client codex` to list all clients. When ready, copy the connection command from the preview.

[Connect one client](https://github.com/sandbaseai/cli/blob/main/handbook/first-client.md) · [Check pricing and troubleshoot](https://github.com/sandbaseai/cli/blob/main/handbook/price-check.md)

**Free access** · [Find a free DeepSeek model](https://sandbaseai.github.io/cli/free-models/) and keep the `:free` suffix in its ID. For data APIs, [check which endpoints share your organization’s free quota](https://sandbaseai.github.io/cli/api-quota/).

| How you want to use SandBase | Start with |
|---|---|
| **Choose by task** | [Choose a media model](docs/guides/media-selection.md) · [Build semantic search](docs/guides/semantic-search.md) |
| **On the platform** | [Quick Start: website](https://www.sandbase.ai/docs/getting-started/quickstart#use-on-website): browse a model or API, enter inputs and view the result |
| **Through an API** | [Quick Start: API](https://www.sandbase.ai/docs/getting-started/quickstart#call-api): create a key and choose [Python SDK](sdk/python/README.md), [TypeScript SDK](sdk/typescript/README.md) or [Go SDK](sdk/go/) |
| **Through an agent** | [Quick Start: AI tools](https://www.sandbase.ai/docs/getting-started/quickstart#use-in-ai-tool) and the [CLI / MCP repository](https://github.com/sandbaseai/cli) |
| **Choose a coding agent’s model** | [Browse language models](https://sandbaseai.github.io/cli/catalog/#filters=type=llm) · [Configure a provider](https://github.com/sandbaseai/cli#use-sandbase-as-your-agents-model-provider). Preview OpenCode with `npx -y @sandbaseai/cli@latest llm opencode --dry-run` without a key or configuration changes. |
| **Connect MCP tools** | [All client setup options](https://sandbaseai.github.io/cli/guides/) · [Codex](https://sandbaseai.github.io/cli/guides/codex/) · [Claude Code](https://sandbaseai.github.io/cli/guides/claude-code/) · [Cursor](https://sandbaseai.github.io/cli/guides/cursor/) · [Gemini CLI](https://sandbaseai.github.io/cli/guides/gemini-cli/) · [MiniMax Code](https://sandbaseai.github.io/cli/guides/minimax-code/) · [OpenClaw](https://sandbaseai.github.io/cli/guides/openclaw/) · [Hermes](https://sandbaseai.github.io/cli/guides/hermes/) · [Rovo CLI](https://sandbaseai.github.io/cli/guides/rovo/) |
| **CLI installation failed** | [Recover from a GitHub download timeout, npm E404 or permission error on macOS or Linux](https://sandbaseai.github.io/cli/#resume) · [Windows PowerShell installation and permission errors](https://sandbaseai.github.io/cli/windows/) |
| **Test the SDKs offline without an API key** | [Python](https://sandbaseai.github.io/cli/sdk-offline/#python) · [JavaScript](https://sandbaseai.github.io/cli/sdk-offline/?lang=js#js) · [Go](https://sandbaseai.github.io/cli/sdk-offline/?lang=go#go) |
| **Keys and quota** | [401 Invalid key](https://sandbaseai.github.io/cli/api-key/#http-401) · [402 on a free model](https://sandbaseai.github.io/cli/free-models/#http-402) · [Remaining API calls and reset time](https://sandbaseai.github.io/cli/api-quota/#remaining) · [Data API 503 recovery](https://sandbaseai.github.io/cli/api-quota/#http-503) |
| **Retry free chat requests** | [429 Rate limit](https://sandbaseai.github.io/cli/free-models/#http-429) · [503 Service unavailable](https://sandbaseai.github.io/cli/free-models/#http-503) |
| **Diagnose SDK errors** | [Python](sdk/python/README.md#diagnose-an-http-failure) · [TypeScript](sdk/typescript/README.md#diagnose-an-http-failure) · [Go](sdk/go/#diagnose-an-http-failure) |

This repository contains SDKs, examples and the daily catalog snapshot. Use the CLI repository to install and connect AI clients, [Skills](https://www.sandbase.ai/skills) for reusable workflows, and [Tools](https://www.sandbase.ai/tools) for browser utilities. Check the current schema, price and free allowance before executing examples; calls may use your balance.

### Try the catalog without an API key

[Search models and APIs in your browser](https://sandbaseai.github.io/cli/catalog/) by task, vendor or ID. Compare snapshot prices or open a local `catalog/index.json` without uploading it. These examples make no model or data API calls.

- [Compare Qwen costs](https://sandbaseai.github.io/cli/text-cost/?model=alibaba%2Fqwen3.7-flash&input=32000&output=1000#compare&filter=qwen). Change the input from 32,000 to 31,999 tokens to check the estimate across a pricing tier.
- [Find models with vision and tool calling](https://sandbaseai.github.io/cli/catalog/#filters=q=vision+models+tool+calling&sort=input&limit=5). Review five matches by base input price and open **Code examples**.
- Compare reverse image search inputs. [Bing Visual Search](docs/models/bing/reverse-image.md#call-it) takes `image_url`, while [Google Lens](docs/models/google/lens.md#call-it) takes `url`.
- [Inspect Exa Search inputs](https://sandbaseai.github.io/cli/catalog/#filters=q=exa%2Fsearch). Expand **Input types and inspection commands**, then select **Load input types and limits** to see that `query` is a required string.

After signing in, run `sandbase inspect exa/search` to check live pricing without running a search.

Try [free chat models](https://sandbaseai.github.io/cli/catalog/#filters=type=llm&free=1) or [web search APIs](https://sandbaseai.github.io/cli/catalog/#filters=q=web-search&type=api). Adjust the filters and open **Create filter link** to share your search.

First visit? Download the [SandBase ZIP](https://github.com/sandbaseai/sandbase/archive/refs/heads/main.zip), extract it and open a terminal in `sandbase-main`. If you already cloned the repository, open its root directory.

From the repository root, use Python 3.9+ to find Exa web search APIs and inspect exa/search. Both commands read local files without making network requests or incurring charges.

**macOS / Linux**

```sh
python3 examples/python/import_catalog.py --search "web search exa" --limit 3
python3 examples/python/import_catalog.py --show exa/search
```

**Windows PowerShell with the Python launcher**

```powershell
py -3 examples/python/import_catalog.py --search "web search exa" --limit 3
py -3 examples/python/import_catalog.py --show exa/search
```

Look for `exa/search` in the results and `Required inputs: query` near the end of the details. Append `--field numResults` to the second command to see the default and allowed range for the number of results.

The `--show` output lists the ID, modes, endpoints, snapshot price and parameters. An asterisk marks required inputs. After signing in, run `sandbase inspect exa/search` to [check the current price](https://sandbaseai.github.io/cli/#inspect) or [verify your key with Python](sdk/python/README.md).

Search by display name with `--search "Exa Search"`. Exact names appear first. For broader results, combine English keywords in any order. Use the returned ID with `--show`. For [Chinese task keywords](README.zh-CN.md), try `--search "文生图"` for text-to-image models.

[Read the full schema offline](docs/guides/offline-catalog.md) using the index’s `record` path. Keep the original `name`, including any `:free` suffix, for API calls.

List only IDs ending in `:free` with `python3 examples/python/import_catalog.py --free-only`. Use `--search "free chat deepseek"` to narrow the results to DeepSeek chat entries. Check current pricing and eligibility before use.

[Test a DeepSeek free chat request](docs/guides/free-chat.md) and distinguish HTTP 402, 429, 503 and incomplete streams. The preview works without a key.

For an asynchronous job, [the curl example](examples/curl/run.sh) prints the run ID while waiting. Use `./examples/curl/run.sh --resume RUN_ID` to check the same job after a disconnect. This only reads its status and does not create a second billable run.

## Set your API key in Bash or Zsh

On Windows, [set and check your key in PowerShell](https://sandbaseai.github.io/cli/api-key/#powershell). The command below is for Bash and Zsh.

Run this line on its own, then paste your [API key](https://www.sandbase.ai/console/keys) at the hidden prompt and press Enter. Run the examples from the same terminal.

```bash
printf 'SandBase API key: ' >&2 && IFS= read -rs SANDBASE_API_KEY && printf '\n' >&2 && export SANDBASE_API_KEY
```

For HTTP 401, [check which key is active](https://sandbaseai.github.io/cli/api-key/#source).

## Your personal agent in one call

Create an agent, give it a job, get the answer. Each agent works in its own sandbox, searches the catalog of <!-- n:total -->8,569<!-- /n:total --> models and APIs, and calls available tools on its own. Agents and sandboxes are free. You pay only for the models and APIs your agent uses.

First [install the Python SDK](sdk/python/README.md) with Python 3.9+ and set `SANDBASE_API_KEY` in the same terminal ([Bash / Zsh](https://sandbaseai.github.io/cli/api-key/#shell) · [PowerShell](https://sandbaseai.github.io/cli/api-key/#powershell)).

```python
from sandbase import SandBase

sb = SandBase()  # reads SANDBASE_API_KEY

agent = sb.create_agent(
    "deepseek/deepseek-v4-flash",
    instructions="You are my research agent. Use SandBase tools for live data.",
)
print("Agent ID:", agent["id"], flush=True)

reply = sb.run_agent(
    agent["id"],
    "What are people on X saying about AI agents today?",
)
print(reply["output"])
```

Running the full example creates a new agent each time. To reuse one, initialize `sb`, skip creation, and pass the saved ID as a string in place of `agent["id"]` in `sb.run_agent`. Each run starts a new session.

The agent can discover an X API, inspect its schema and price, and call it to answer with source links. Results and completion time depend on the selected model and upstream services.

<details>
<summary><b>How the agent gets its tools</b></summary>

Every new agent comes with the SandBase tools (discover, inspect, run) by default. You don't need to configure anything. If you set `mcp_connections` yourself, the list replaces the default:

```python
# add your own MCP server and keep the SandBase tools
mcp_connections=[
    {"connection_id": "builtin:sandbase", "server_label": "sandbase_builtin", "required": True},
    {"connection_id": "mcp_...", "server_label": "github", "required": True},
]

# a plain chat agent without tools
mcp_connections=[]
```

The built-in entry must use `server_label: "sandbase_builtin"`. Any other label returns `400`.
</details>

To continue the same conversation, pass the **session ID** to `sb.send(reply["session_id"], "...")`. Save that ID to resume later. Use the [Sessions guide](https://www.sandbase.ai/docs/agents/sessions#status-and-failures) to check the run status or diagnose a failure.

You can also deploy the agent as an HTTP Service (`sb.invoke_service(...)`) or schedule it. TypeScript and Go provide `runAgent` and `RunAgent`. For the official OpenAI SDK, see the [Python example](examples/agents/python/openai_agents.py).

## What your agent gets

| | | Price |
|---|---|---|
| 🧰 **A toolkit** | <!-- n:total -->8,569<!-- /n:total --> models and APIs: LLMs, image, video and audio models, plus social, search, SEO, e-commerce and finance data from <!-- n:platforms -->1,074<!-- /n:platforms --> platforms | Pay as you go · **100 free API calls / day** |
| 📦 **A place to work** | An isolated sandbox for code, commands and files, compatible with the E2B SDK | **Free** |
| 🤖 **A job** | Sessions, HTTP Services and Schedules on the OpenAgentCore runtime, called through the OpenAI Agents API | **Free** |

## Pick your path

| You are | Start here |
|---|---|
| **Building a personal agent** | [The example above](#your-personal-agent-in-one-call) and the [Python SDK](sdk/python/README.md) · [TypeScript SDK](sdk/typescript/README.md) · [Go SDK](sdk/go/) clients |
| **Using Claude Code, Codex or Cursor** | [Install the CLI](https://sandbaseai.github.io/cli/#install) with Node.js 20 or later, then choose one client · [Claude Code](https://sandbaseai.github.io/cli/guides/claude-code/) · [Codex](https://sandbaseai.github.io/cli/guides/codex/) · [Cursor](https://sandbaseai.github.io/cli/guides/cursor/) |
| **Calling a model or API from your app** | [Call the pieces directly](#call-the-pieces-directly) |
| **Running a gateway or relay** (new-api, one-api, LiteLLM) | [Relay guide](docs/guides/relay-platforms.md) and [price files](exports/) |
| **An API provider** | [Add your API](integrations/README.md) with a pull request |

## Call the pieces directly

Everything your agent uses is also available to your own code with the same key.

[Preview Exa Search inputs](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#preview) without a key. To run a live search, [set your key](#set-your-api-key-in-bash-or-zsh) and choose either curl or [Python](sdk/python).

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "exa/search", "query": "AI agents"}'
```

```python
from sandbase import SandBase

sb = SandBase()
print(sb.run("exa/search", query="AI agents"))
```

**Optional video generation.** Running this separate example submits a video job and may incur charges.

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

**A sandbox.** Keep the official E2B SDK and point it at SandBase:

```python
# pip install e2b
import os
from e2b import Sandbox

os.environ["E2B_API_KEY"] = os.environ["SANDBASE_API_KEY"]
os.environ["E2B_API_URL"] = "https://sandbox.sandbase.ai"
os.environ["E2B_DOMAIN"] = "sandbox.sandbase.ai"

sbx = Sandbox.create("tpl_...", timeout=120)  # template ids: catalog/sandbox.json
print(sbx.commands.run("python3 -c 'print(40 + 2)'").stdout)
sbx.kill()
```

<details>
<summary><b>TypeScript</b></summary>

```ts
// sdk/typescript: one file, no dependencies
// After building sdk/typescript; see its README for installation.
import { SandBase } from "./sdk/typescript/dist/index.js";

const sb = new SandBase();
const result = await sb.run("exa/search", {
  query: "AI agents",
});
console.log(result.output ?? result.outputs ?? result);
```
</details>

<details>
<summary><b>Go</b></summary>

**Go** · [Set up the Go module](sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "exa/search", sandbase.Params{"query": "AI agents"})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

</details>

<details>
<summary><b>LLMs with the OpenAI SDK</b></summary>

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.sandbase.ai/v1",
    api_key=os.environ["SANDBASE_API_KEY"],
)
client.chat.completions.create(
    model="openai/gpt-6.1-sol",
    messages=[{"role": "user", "content": "Hi"}],
)
```

The Anthropic Messages (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.
</details>

<details>
<summary><b>HTTP file (VS Code / JetBrains)</b></summary>

Open [`examples/http/sandbase.http`](examples/http/sandbase.http) and click *Send Request*. It covers sync and async runs, costs, images, video with webhooks, LLMs, Agents and sandbox templates.
</details>

## What's inside

<!-- inside:en -->
891 AI models · 7,678 data APIs · 2027-01-02 UTC · Includes 2 marked “Coming soon”

| Category | Count | Model types or sample platforms |
|---|---:|---|
| **AI models** | 891 | [135 LLMs](https://sandbaseai.github.io/cli/catalog/#filters=type=llm), [327 video](https://sandbaseai.github.io/cli/catalog/#filters=type=video), [256 image](https://sandbaseai.github.io/cli/catalog/#filters=type=image), [171 audio](https://sandbaseai.github.io/cli/catalog/#filters=type=audio), [2 embedding models](https://sandbaseai.github.io/cli/catalog/#filters=type=embedding) |
| [Social & content](docs/platforms/README.md#category-social) | 2,270 | [Douyin](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Douyin%22&type=api), [TikTok](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22TikTok%22&type=api), [Instagram](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Instagram%22&type=api) |
| [Search, SEO & web data](docs/platforms/README.md#category-search) | 666 | [DataForSEO](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22DataForSEO%22&type=api), [Google](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Google%22&type=api), [Ahrefs](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Ahrefs%22&type=api) |
| [E-commerce, apps & reviews](docs/platforms/README.md#category-commerce) | 1,045 | [1688](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%221688%22&type=api), [Amazon](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Amazon%22&type=api), [Channel3](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Channel3%22&type=api) |
| [Finance, crypto & markets](docs/platforms/README.md#category-finance) | 845 | [Polymarket](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Polymarket%22&type=api), [Crypto Market](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Crypto%20Market%22&type=api), [FRED](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22FRED%22&type=api) |
| [Companies, people & jobs](docs/platforms/README.md#category-business) | 259 | [SEC EDGAR](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22SEC%20EDGAR%22&type=api), [ATS Job Boards](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22ATS%20Job%20Boards%22&type=api), [Companies House](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Companies%20House%22&type=api) |
| [Travel, weather & listings](docs/platforms/README.md#category-local) | 548 | [Natural Hazards](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Natural%20Hazards%22&type=api), [Eventbrite](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Eventbrite%22&type=api), [Google Maps](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Google%20Maps%22&type=api) |
| [Public records, health & research](docs/platforms/README.md#category-public) | 1,117 | [FDA](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22FDA%22&type=api), [Government Contracts](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Government%20Contracts%22&type=api), [Vehicle Data](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Vehicle%20Data%22&type=api) |
| [Developer tools & AI resources](docs/platforms/README.md#category-developer) | 533 | [Notion](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Notion%22&type=api), [Railway](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Railway%22&type=api), [xAI](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22xAI%22&type=api) |
| [Sports & esports](docs/platforms/README.md#category-sports) | 183 | [Cito](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Cito%22&type=api), [ESPN](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22ESPN%22&type=api), [Sleeper](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Sleeper%22&type=api) |
| [Other data APIs](docs/platforms/README.md#category-more) | 212 | [World Bank](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22World%20Bank%22&type=api), [Visor](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Visor%22&type=api), [Environment and Climate Change](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Environment%20and%20Climate%20Change%22&type=api) |
<!-- /inside:en -->

[Browse all models and APIs](docs/INDEX.md) · [Browse by platform](docs/platforms/README.md)

<details>
<summary>Popular platform guides</summary>

[TikTok](docs/platforms/tiktok.md) · [Instagram](docs/platforms/instagram.md) · [YouTube](docs/platforms/youtube.md) · [LinkedIn](docs/platforms/linkedin.md) · [Reddit](docs/platforms/reddit.md) · [Douyin](docs/platforms/douyin.md) · [Xiaohongshu](docs/platforms/xiaohongshu.md) · [DataForSEO](docs/platforms/dataforseo.md) · [Polymarket](docs/platforms/polymarket.md) · [OpenAI](docs/platforms/openai.md) · [Google](docs/platforms/google.md) · [Kling](docs/platforms/kwaivgi.md)

</details>

## Pricing

Every model record linked by the `record` field in [the index](catalog/index.json) has a structured `pricing` field. If the price depends on parameters, a precomputed price table shows the cost before you call:

```jsonc
// catalog/models/openai/gpt-image-2.5-flare.json → pricing.price_examples
{ "params": { "quality": "low",  "resolution": "1k" }, "usd": 0.01 }
{ "params": { "quality": "high", "resolution": "2k" }, "usd": 0.15 }
{ "params": { "quality": "max",  "resolution": "4k" }, "usd": 1 }
```

- **Free:** sandboxes, Agents, and 100 data-API calls per organization per day (resets 00:00 UTC).
- **Pay as you go:** everything else, at the list price in USD. Failed calls are not charged.
- **Actual cost of a run:** `sb.cost(id)` or `GET /v1/tasks/{id}/cost`.
- **Price history:** the catalog refreshes daily, so `git log -p catalog/` shows every price change.

<details>
<summary><b>Pricing models</b></summary>

| `pricing.model` | Meaning |
|---|---|
| `per_call` | Flat price per successful call |
| `per_token` | `per_million_tokens.input / output`, plus cache multipliers |
| `formula` | Depends on parameters; see `price_examples` and `reference_price` |
| `usage_based` | Metered per call; `reference_price` is typical |
| `free` | No charge |
</details>

<details>
<summary><b>Sync, async and errors</b></summary>

- **sync:** `POST /v1/run` returns `200` with `status: "completed"` and the result in `output` / `outputs`.
- **async:** `POST /v1/run` returns `{"id", "status": "pending"}`. Poll `GET /v1/run/{id}`, or pass `webhook_url` (image, video, audio).
- Only send a `mode` listed in the model record. Unsupported modes return `400`.
- `400` invalid input (checked against `input_schema` before any charge) · `401` bad key · `402` insufficient balance · `429` rate or free-quota limit.
</details>

<details>
<summary><b>Repository layout</b></summary>

| Path | Contents |
|---|---|
| `catalog/index.json` | Every model and API: name, type, modes, endpoint, price summary |
| `record` path from the index | Full record: description, `input_schema`, output schema, modes, pricing, examples |
| `catalog/skills.json`, `catalog/sandbox.json` | Public Skills; sandbox connection settings and templates |
| `docs/` | One page per model and per platform, with code in four languages |
| `openapi/sandbase.openapi.json` | OpenAPI 3.1. Import it into Postman, Apifox, gateways or SDK generators |
| `sdk/python`, `sdk/typescript`, `sdk/go` | Dependency-free clients for models, APIs and Agents |
| `examples/` | `.http`, curl, sandboxes (E2B), Agents (OpenAI SDK) |
| `exports/` | Price and model files for new-api / one-api, LiteLLM, OpenRouter-format tools, and CSV |
| `llms.txt` | A map of this repository for AI assistants |
</details>

<details>
<summary><b>FAQ</b></summary>

**Is SandBase OpenAI-compatible?** Yes. Chat Completions, Responses and the Agents API work with the official OpenAI SDKs at `https://api.sandbase.ai/v1`.

**Can I keep my E2B code?** Yes. Change `E2B_API_KEY`, `E2B_API_URL` and `E2B_DOMAIN`.

**How do I get TikTok, Instagram, YouTube, Douyin or Xiaohongshu data?** Find the endpoint on its [platform page](docs/platforms/README.md) and call `POST /v1/run` with its `model` name. You don't need an account with each platform.

**What is free?** Sandboxes, Agents, and 100 data-API calls a day.

**Can AI coding agents use this?** Yes. [SandBase CLI / MCP](https://github.com/sandbaseai/cli) supports Claude Code, Codex, Cursor and other clients. [Choose your client to see setup commands](https://sandbaseai.github.io/cli/#install). AI assistants can also read [`llms.txt`](llms.txt).
</details>

## Add your API

API owners can propose an integration with a pull request under [`integrations/`](integrations/README.md). CI validates it, a maintainer reviews it, and merging starts an automated rollout to every SandBase key.

## Contributing

Missing a model or API? [Request it here](https://github.com/sandbaseai/sandbase/issues/new?template=capability-request.yml). For help connecting an AI client, see the [CLI support guide](https://github.com/sandbaseai/cli/blob/main/SUPPORT.md).

Found a wrong field or price? Open a [catalog issue](https://github.com/sandbaseai/sandbase/issues/new?template=catalog-issue.yml). SDK and example pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). If SandBase saves you an integration, a ⭐ helps others find it.

Code is licensed under [Apache-2.0](LICENSE). For the catalog data, see [NOTICE.md](NOTICE.md).
