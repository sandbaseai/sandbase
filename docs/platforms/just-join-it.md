# Just Join IT API: 8 endpoints with pricing and code examples

Call 8 Just Join IT endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`justjoin-it/companies`](../models/justjoin-it/companies.md) | Find an employer's profile slug for company_profile / company_offers, or list the employers hiring in a city or industry. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fcompanies#inspect) |
| [`justjoin-it/company-offers`](../models/justjoin-it/company-offers.md) | Everything one company currently advertises on justjoin.it; the slugs feed get_offer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fcompany-offers#inspect) |
| [`justjoin-it/company-profile`](../models/justjoin-it/company-profile.md) | Employer background for a company found through search_offers (company_profile_slug), companies or get_offer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fcompany-profile#inspect) |
| [`justjoin-it/get-offer`](../models/justjoin-it/get-offer.md) | Full detail and live open status of one offer found through search_offers, company_offers or a justjoin.it link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fget-offer#inspect) |
| [`justjoin-it/job-categories`](../models/justjoin-it/job-categories.md) | Look up the category keys that search_offers, suggest and offer_facets accept. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fjob-categories#inspect) |
| [`justjoin-it/offer-facets`](../models/justjoin-it/offer-facets.md) | Get active job posting counts aggregated by category, experience, contract, and location using keyword, salary, and employment filter… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Foffer-facets#inspect) |
| [`justjoin-it/search-offers`](../models/justjoin-it/search-offers.md) | Current open vacancies for a keyword, category, city or seniority on the Polish IT market; the slugs it returns feed get_offer and the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fsearch-offers#inspect) |
| [`justjoin-it/suggest`](../models/justjoin-it/suggest.md) | Turn a free-text idea into the titles, skills or employers the site knows before calling search_offers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=justjoin-it%2Fsuggest#inspect) |

## Quick start

[Preview `justjoin-it/companies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=justjoin-it%2Fcompanies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justjoin-it/companies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
