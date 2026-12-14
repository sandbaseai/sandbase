# Reclame Aqui API: 7 endpoints with pricing and code examples

Call 7 Reclame Aqui endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`reclame-aqui/company`](../models/reclame-aqui/company.md) | Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL). | about $0.01 per call |
| [`reclame-aqui/company-complaints`](../models/reclame-aqui/company-complaints.md) | List or paginate a company's complaints. | about $0.01 per call |
| [`reclame-aqui/complaint`](../models/reclame-aqui/complaint.md) | Read one complaint's text, the company reply and the consumer's evaluation. | about $0.01 per call |
| [`reclame-aqui/search-companies`](../models/reclame-aqui/search-companies.md) | Start here to resolve a company's shortname and numeric id from a name or CNPJ before calling company, company_complaints or… | about $0.01 per call |
| [`reclame-aqui/search-complaints`](../models/reclame-aqui/search-complaints.md) | Find complaints about a topic ('reembolso', a product name) across Reclame Aqui or within one company. | about $0.01 per call |
| [`reclame-aqui/segment-ranking`](../models/reclame-aqui/segment-ranking.md) | Rank companies in a category, e.g. | about $0.01 per call |
| [`reclame-aqui/segments`](../models/reclame-aqui/segments.md) | Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/company"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
