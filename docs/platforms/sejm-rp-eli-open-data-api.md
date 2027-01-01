# Sejm RP & ELI Open Data API API: 4 endpoints with pricing and code examples

Call 4 Sejm RP & ELI Open Data API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sejm-gov-pl/get-act`](../models/sejm-gov-pl/get-act.md) | Inspecting dates, legal status, keywords, issuer, and text availability for a known Dziennik Ustaw or Monitor Polski act. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sejm-gov-pl%2Fget-act#inspect) |
| [`sejm-gov-pl/get-mp`](../models/sejm-gov-pl/get-mp.md) | Retrieving detailed biographical, electoral, and parliamentary club information for one Sejm MP. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sejm-gov-pl%2Fget-mp#inspect) |
| [`sejm-gov-pl/list-mps`](../models/sejm-gov-pl/list-mps.md) | Retrieving the roster of Polish MPs for a given Sejm term (default term 10) or filtering MPs by party club or region. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sejm-gov-pl%2Flist-mps#inspect) |
| [`sejm-gov-pl/search-acts`](../models/sejm-gov-pl/search-acts.md) | Finding Polish statutes, regulations, or official gazette publications by keyword, year, or journal. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sejm-gov-pl%2Fsearch-acts#inspect) |

## Quick start

[Preview `sejm-gov-pl/get-act` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sejm-gov-pl%2Fget-act) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sejm-gov-pl/get-act", "eli": "DU/2024/1984"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
