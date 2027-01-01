# Federal Register of Legislation API: 3 endpoints with pricing and code examples

Call 3 Federal Register of Legislation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`legislation-gov-au/get-title`](../models/legislation-gov-au/get-title.md) | Inspecting status, making date, series number, originating bill URI, and name/status history for a known Federal Register title. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=legislation-gov-au%2Fget-title#inspect) |
| [`legislation-gov-au/list-versions`](../models/legislation-gov-au/list-versions.md) | Tracking point-in-time compilations, start/end dates, registration IDs, and amendment history for a specific Federal Register title. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=legislation-gov-au%2Flist-versions#inspect) |
| [`legislation-gov-au/search-titles`](../models/legislation-gov-au/search-titles.md) | Finding Australian Acts, legislative instruments, notifiable instruments, or gazettes by title or status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=legislation-gov-au%2Fsearch-titles#inspect) |

## Quick start

[Preview `legislation-gov-au/get-title` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=legislation-gov-au%2Fget-title) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "legislation-gov-au/get-title", "id": "C2004A03712"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
