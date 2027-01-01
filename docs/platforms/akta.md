# Akta API: 8 endpoints with pricing and code examples

Call 8 Akta endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`akta/companies`](../models/akta/companies.md) | Build a list of companies matching industry, location and funding filters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=akta%2Fcompanies#inspect) |
| [`akta/company-headcount-trends`](../models/akta/company-headcount-trends.md) | Get a company's employee count and growth trends by department. | [$0.125 per call](https://sandbaseai.github.io/cli/?model=akta%2Fcompany-headcount-trends#inspect) |
| [`akta/company-website-traffic`](../models/akta/company-website-traffic.md) | Get a company website's monthly visits, engagement and traffic sources. | [$0.075 per call](https://sandbaseai.github.io/cli/?model=akta%2Fcompany-website-traffic#inspect) |
| [`akta/concise`](../models/akta/concise.md) | Get a condensed all-section company profile at a flat price. | [$0.15 per call](https://sandbaseai.github.io/cli/?model=akta%2Fconcise#inspect) |
| [`akta/filters-list`](../models/akta/filters-list.md) | List every filter key accepted by company list generation. Free. | [$0 per run](https://sandbaseai.github.io/cli/?model=akta%2Ffilters-list#inspect) |
| [`akta/filters-options`](../models/akta/filters-options.md) | Get the allowed values for company list filter keys. Free. | [$0 per run](https://sandbaseai.github.io/cli/?model=akta%2Ffilters-options#inspect) |
| [`akta/markdown`](../models/akta/markdown.md) | Get selected company profile sections as one Markdown document. | [variable (reference: $0.025)](https://sandbaseai.github.io/cli/?model=akta%2Fmarkdown#inspect) |
| [`akta/news-by-id`](../models/akta/news-by-id.md) | Fetch complete news article records by their article ids. | [variable (reference: $0.0005)](https://sandbaseai.github.io/cli/?model=akta%2Fnews-by-id#inspect) |

## Quick start

[Preview `akta/companies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=akta%2Fcompanies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "akta/companies", "filters": {"location.hq.country": ["USA"], "firmographic.founded_year": {"gte": 2022}}}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
