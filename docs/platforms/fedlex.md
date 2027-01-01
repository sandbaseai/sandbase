# Fedlex API: 3 endpoints with pricing and code examples

Call 3 Fedlex endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`admin-ch/get-legislation`](../models/admin-ch/get-legislation.md) | Retrieving SR classification, effective dates, enforcement status, and official German/French/Italian/English/Romansh titles for a known… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=admin-ch%2Fget-legislation#inspect) |
| [`admin-ch/list-by-year`](../models/admin-ch/list-by-year.md) | List Swiss federal acts and ordinances enacted in a target year. Retrieve titles, official identifiers, force status, and publication… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=admin-ch%2Flist-by-year#inspect) |
| [`admin-ch/search-legislation`](../models/admin-ch/search-legislation.md) | Finding Swiss federal acts, ordinances, or treaties by title or SR classification number across German, French, Italian, English, or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=admin-ch%2Fsearch-legislation#inspect) |

## Quick start

[Preview `admin-ch/get-legislation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=admin-ch%2Fget-legislation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "admin-ch/get-legislation", "eli": "eli/cc/1999/404"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
