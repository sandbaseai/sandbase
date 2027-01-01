# China Government Procurement API: 4 endpoints with pricing and code examples

Call 4 China Government Procurement endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`china-gov-procurement/latest-tenders`](../models/china-gov-procurement/latest-tenders.md) | List recent public procurement notices across multiple categories with optional keyword, region, and government scope filters. | [$0.048 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Flatest-tenders#inspect) |
| [`china-gov-procurement/tender-categories`](../models/china-gov-procurement/tender-categories.md) | List the procurement notice categories from China Government Procurement, including category codes and paging limits, with an optional… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Ftender-categories#inspect) |
| [`china-gov-procurement/tender-detail`](../models/china-gov-procurement/tender-detail.md) | Look up Chinese government procurement notice details, including buyer information, budget amounts, and full text, using an announcement… | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Ftender-detail#inspect) |
| [`china-gov-procurement/tenders`](../models/china-gov-procurement/tenders.md) | List government procurement notices across China sorted by newest first, filtered by category, province, and keyword. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=china-gov-procurement%2Ftenders#inspect) |

## Quick start

[Preview `china-gov-procurement/latest-tenders` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=china-gov-procurement%2Flatest-tenders) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "china-gov-procurement/latest-tenders"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
