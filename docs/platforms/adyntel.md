# Adyntel API: 7 endpoints with pricing and code examples

Call 7 Adyntel endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`adyntel/google-ads`](../models/adyntel/google-ads.md) | Read one page of Google search, image, or video ads for a company domain. | about $0.112 per call |
| [`adyntel/google-keywords`](../models/adyntel/google-keywords.md) | Compare paid and organic keyword counts, traffic, budget, and CPC for one domain. | about $0.112 per call |
| [`adyntel/linkedin-company-ads`](../models/adyntel/linkedin-company-ads.md) | Read one page of LinkedIn ads for a company domain or a LinkedIn page id. | about $0.112 per call |
| [`adyntel/linkedin-keyword-search`](../models/adyntel/linkedin-keyword-search.md) | Search the LinkedIn ad library by keyword and read one page. | about $0.112 per call |
| [`adyntel/meta-ads-library-advertiser`](../models/adyntel/meta-ads-library-advertiser.md) | Read one page of Facebook and Instagram ads for a company domain or a Facebook page. | about $0.112 per call |
| [`adyntel/meta-ads-library-search`](../models/adyntel/meta-ads-library-search.md) | Search the Meta ad library by keyword and read one page. | about $0.112 per call |
| [`adyntel/tiktok-ads-company`](../models/adyntel/tiktok-ads-company.md) | Read TikTok brand ads for a company domain. | about $0.112 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/google-ads", "company_domain": "nike.com"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
