# Adyntel API: 7 endpoints with pricing and code examples

Call 7 Adyntel endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`adyntel/google-ads`](../models/adyntel/google-ads.md) | Read one page of Google search, image, or video ads for a company domain. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Fgoogle-ads#inspect) |
| [`adyntel/google-keywords`](../models/adyntel/google-keywords.md) | Compare paid and organic keyword counts, traffic, budget, and CPC for one domain. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Fgoogle-keywords#inspect) |
| [`adyntel/linkedin-company-ads`](../models/adyntel/linkedin-company-ads.md) | Read one page of LinkedIn ads for a company domain or a LinkedIn page id. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Flinkedin-company-ads#inspect) |
| [`adyntel/linkedin-keyword-search`](../models/adyntel/linkedin-keyword-search.md) | Search the LinkedIn ad library by keyword and read one page. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Flinkedin-keyword-search#inspect) |
| [`adyntel/meta-ads-library-advertiser`](../models/adyntel/meta-ads-library-advertiser.md) | Read one page of Facebook and Instagram ads for a company domain or a Facebook page. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Fmeta-ads-library-advertiser#inspect) |
| [`adyntel/meta-ads-library-search`](../models/adyntel/meta-ads-library-search.md) | Search the Meta ad library by keyword and read one page. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Fmeta-ads-library-search#inspect) |
| [`adyntel/tiktok-ads-company`](../models/adyntel/tiktok-ads-company.md) | Read TikTok brand ads for a company domain. | [variable (reference: $0.112)](https://sandbaseai.github.io/cli/?model=adyntel%2Ftiktok-ads-company#inspect) |

## Quick start

[Preview `adyntel/google-ads` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=adyntel%2Fgoogle-ads) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/google-ads", "company_domain": "nike.com"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
