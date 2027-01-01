# business.gov.au API: 4 endpoints with pricing and code examples

Call 4 business.gov.au endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`business-gov-au/get-grant`](../models/business-gov-au/get-grant.md) | Reading eligibility rules, funding amounts, and application details for a grant returned by list_grants. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=business-gov-au%2Fget-grant#inspect) |
| [`business-gov-au/get-page`](../models/business-gov-au/get-page.md) | Reading full content of an Australian business guide, registration rule page, or news article. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=business-gov-au%2Fget-page#inspect) |
| [`business-gov-au/list-grants`](../models/business-gov-au/list-grants.md) | Discovering Australian federal, state, and territory business grants, rebates, and funding programs by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=business-gov-au%2Flist-grants#inspect) |
| [`business-gov-au/list-news`](../models/business-gov-au/list-news.md) | Monitoring Australian small business compliance updates, cybersecurity guidance, and government announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=business-gov-au%2Flist-news#inspect) |

## Quick start

[Preview `business-gov-au/get-grant` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=business-gov-au%2Fget-grant) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "business-gov-au/get-grant", "slug": "10000-gigs-the-victorian-gig-fund"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
