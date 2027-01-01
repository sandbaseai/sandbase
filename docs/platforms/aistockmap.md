# Aistockmap API: 12 endpoints with pricing and code examples

Call 12 Aistockmap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aistockmap/get-company`](../models/aistockmap/get-company.md) | Use after search_companies when you have a code (or paste a https://aistockmap.com/c/{code}/ URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-company#inspect) |
| [`aistockmap/get-company-news`](../models/aistockmap/get-company-news.md) | Use for headlines about a company. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-company-news#inspect) |
| [`aistockmap/get-company-topic-summary`](../models/aistockmap/get-company-topic-summary.md) | Use for a company x topic pair from get_company topics. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-company-topic-summary#inspect) |
| [`aistockmap/get-daily-report`](../models/aistockmap/get-daily-report.md) | Use for the day's featured topic/company. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-daily-report#inspect) |
| [`aistockmap/get-market-indices`](../models/aistockmap/get-market-indices.md) | Use for a one-call market overview. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-market-indices#inspect) |
| [`aistockmap/get-price-history`](../models/aistockmap/get-price-history.md) | Use for quote dates and prices over time. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-price-history#inspect) |
| [`aistockmap/get-quotes`](../models/aistockmap/get-quotes.md) | Use for current quotes of known codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-quotes#inspect) |
| [`aistockmap/get-topic`](../models/aistockmap/get-topic.md) | Use with a topic id from list_topics or a company's topics. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fget-topic#inspect) |
| [`aistockmap/list-mops-announcements`](../models/aistockmap/list-mops-announcements.md) | Use for Taiwan corporate disclosures. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Flist-mops-announcements#inspect) |
| [`aistockmap/list-topic-companies`](../models/aistockmap/list-topic-companies.md) | Use for the AI summaries of a whole Taiwan topic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Flist-topic-companies#inspect) |
| [`aistockmap/list-topics`](../models/aistockmap/list-topics.md) | Use to discover topic ids for get_topic, list_topic_companies and get_company_topic_summary. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Flist-topics#inspect) |
| [`aistockmap/search-companies`](../models/aistockmap/search-companies.md) | Start here to resolve a company name or partial code into the exact code every other function needs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aistockmap%2Fsearch-companies#inspect) |

## Quick start

[Preview `aistockmap/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aistockmap%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aistockmap/get-company", "code": "2330"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
