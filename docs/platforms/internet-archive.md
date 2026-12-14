# Internet Archive API: 3 endpoints with pricing and code examples

Call 3 Internet Archive endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`wayback-machine/content`](../models/wayback-machine/content.md) | Retrieve readable static text and title from an exact archived HTML capture, or the verbatim text of a plain-text, XML/RSS or JSON… | about $0.01 per call |
| [`wayback-machine/history`](../models/wayback-machine/history.md) | Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties. | about $0.01 per call |
| [`wayback-machine/oldest`](../models/wayback-machine/oldest.md) | Find when a website first appeared in the Internet Archive, or get its oldest archived page. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wayback-machine/content", "timestamp": "20240413234824", "url": "https://www.firecrawl.dev/"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
