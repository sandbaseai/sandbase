# Claude API: 6 endpoints with pricing and code examples

Call 6 Claude endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`claude-com/get-page`](../models/claude-com/get-page.md) | To read a claude.com page an agent was given or found: a customer story, an announcement article, a product page such as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-com%2Fget-page#inspect) |
| [`claude-com/get-pricing`](../models/claude-com/get-pricing.md) | To answer what a Claude plan costs, what each plan includes, how Team seats are priced, or what a Claude model costs per token as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-com%2Fget-pricing#inspect) |
| [`claude-com/list-customers`](../models/claude-com/list-customers.md) | To find which companies use Claude for an industry, product or region (case studies), then read a story with get_page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-com%2Flist-customers#inspect) |
| [`claude-com/list-marketplace`](../models/claude-com/list-marketplace.md) | To find which connectors or plugins exist for a tool or task (for example a CRM, Google Drive or code review), who posts them, which… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-com%2Flist-marketplace#inspect) |
| [`claude-com/search-docs`](../models/claude-com/search-docs.md) | To find which claude.com help page covers a claude.ai feature or admin task, then read it with get_page using the hit's `path` and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-com%2Fsearch-docs#inspect) |
| [`claude-com/search-resources`](../models/claude-com/search-resources.md) | To find Claude announcements, best-practice articles, guides, webinars or videos about a topic or product, with dates, then read one with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-com%2Fsearch-resources#inspect) |

## Quick start

[Preview `claude-com/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=claude-com%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/get-page", "path": "docs/connectors/mcp-tunnels/overview"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
