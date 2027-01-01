# Korean Law Information Center API: 3 endpoints with pricing and code examples

Call 3 Korean Law Information Center endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`korea-law/law`](../models/korea-law/law.md) | Quoting or checking what a Korean law says, now or on a past date. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=korea-law%2Flaw#inspect) |
| [`korea-law/search`](../models/korea-law/search.md) | Finding a Korean law's exact title or id from a keyword, or browsing laws on a topic. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=korea-law%2Fsearch#inspect) |
| [`korea-law/versions`](../models/korea-law/versions.md) | Tracing how a Korean law changed, or getting the id of an older or upcoming version. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=korea-law%2Fversions#inspect) |

## Quick start

[Preview `korea-law/law` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=korea-law%2Flaw) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "korea-law/law", "articles": ["60"], "name": "근로기준법"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
