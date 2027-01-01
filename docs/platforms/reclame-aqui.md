# Reclame Aqui API: 7 endpoints with pricing and code examples

Call 7 Reclame Aqui endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`reclame-aqui/company`](../models/reclame-aqui/company.md) | Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fcompany#inspect) |
| [`reclame-aqui/company-complaints`](../models/reclame-aqui/company-complaints.md) | List or paginate a company's complaints. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fcompany-complaints#inspect) |
| [`reclame-aqui/complaint`](../models/reclame-aqui/complaint.md) | Read one complaint's text, the company reply and the consumer's evaluation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fcomplaint#inspect) |
| [`reclame-aqui/search-companies`](../models/reclame-aqui/search-companies.md) | Start here to resolve a company's shortname and numeric id from a name or CNPJ before calling company, company_complaints or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fsearch-companies#inspect) |
| [`reclame-aqui/search-complaints`](../models/reclame-aqui/search-complaints.md) | Find complaints about a topic ('reembolso', a product name) across Reclame Aqui or within one company. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fsearch-complaints#inspect) |
| [`reclame-aqui/segment-ranking`](../models/reclame-aqui/segment-ranking.md) | Pull company rankings across industry segments. Retrieve reputation tiers, satisfaction scores, and resolution metrics by main segment and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fsegment-ranking#inspect) |
| [`reclame-aqui/segments`](../models/reclame-aqui/segments.md) | Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reclame-aqui%2Fsegments#inspect) |

## Quick start

[Preview `reclame-aqui/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=reclame-aqui%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/company", "shortname": "magazine-luiza-loja-online"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
