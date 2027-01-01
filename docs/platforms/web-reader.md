# Web Reader API: 4 endpoints with pricing and code examples

Call 4 Web Reader endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`web-reader/check-robots`](../models/web-reader/check-robots.md) | Look up crawler access permissions for a public web address based on the host site's robots.txt directives. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=web-reader%2Fcheck-robots#inspect) |
| [`web-reader/crawl-site`](../models/web-reader/crawl-site.md) | Get Markdown content from multiple linked pages on a single domain starting from a base URL. | [$0.002937 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=web-reader%2Fcrawl-site#inspect) |
| [`web-reader/read-url`](../models/web-reader/read-url.md) | Get clean Markdown text and metadata from a public web page by providing its URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=web-reader%2Fread-url#inspect) |
| [`web-reader/read-urls`](../models/web-reader/read-urls.md) | Get parsed Markdown content and metadata for up to 20 public web addresses in a single call. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=web-reader%2Fread-urls#inspect) |

## Quick start

[Preview `web-reader/check-robots` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=web-reader%2Fcheck-robots) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web-reader/check-robots", "url": "https://www.python.org/about/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
