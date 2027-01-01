# Trustpilot API: 6 endpoints with pricing and code examples

Call 6 Trustpilot endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`trustpilot/categories`](../models/trustpilot/categories.md) | Retrieve all top-level categories and their sub-categories available on Trustpilot. | $0.01 per call |
| [`trustpilot/companies-by-category`](../models/trustpilot/companies-by-category.md) | List companies within a specific category with pagination. Returns companies sorted by trust score. | $0.01 per call |
| [`trustpilot/company-overview`](../models/trustpilot/company-overview.md) | Get full company profile overview including TrustScore, rating distribution, AI summary, and initial reviews. | $0.03 per call |
| [`trustpilot/company-review-summary`](../models/trustpilot/company-review-summary.md) | Get AI summary, review topics, rating breakdown, and recent review texts for a company. Accepts either a direct company domain or a search… | $0.05 per call |
| [`trustpilot/company-reviews`](../models/trustpilot/company-reviews.md) | Pull Trustpilot reviews for any company by brand name: star ratings, review text, dates, and reviewer details as clean JSON. | variable (reference: $0.0008) |
| [`trustpilot/search-companies`](../models/trustpilot/search-companies.md) | Search for companies by name or keyword. Returns basic company info including domain, trust score, star rating, and review count. | $0.03 per call |

## Quick start

[Preview `trustpilot/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=trustpilot%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trustpilot/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
