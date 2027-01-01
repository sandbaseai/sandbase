# Gov.kr API: 6 endpoints with pricing and code examples

Call 6 Gov.kr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gov-kr/benefit-detail`](../models/gov-kr/benefit-detail.md) | After benefit_search or benefit_suggest returned a svc_seq, or when given a plus.gov.kr benefitSrvcDtl URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-kr%2Fbenefit-detail#inspect) |
| [`gov-kr/benefit-filters`](../models/gov-kr/benefit-filters.md) | Before benefit_search with a region, field or situation filter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-kr%2Fbenefit-filters#inspect) |
| [`gov-kr/benefit-search`](../models/gov-kr/benefit-search.md) | Search South Korean public benefit programs by keyword, province, district, or category code to retrieve service IDs and basic application… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-kr%2Fbenefit-search#inspect) |
| [`gov-kr/benefit-suggest`](../models/gov-kr/benefit-suggest.md) | Resolve a partial or colloquial benefit name to a svc_seq for benefit_detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-kr%2Fbenefit-suggest#inspect) |
| [`gov-kr/service-detail`](../models/gov-kr/service-detail.md) | After service_search returned srvc_id/type_sn, or when given a plus.gov.kr searchdtl URL or a www.gov.kr AA020InfoCappView.do URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-kr%2Fservice-detail#inspect) |
| [`gov-kr/service-search`](../models/gov-kr/service-search.md) | Find an administrative service (certificate, registration, application) by keyword; then call service_detail with srvc_id and type_sn. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-kr%2Fservice-search#inspect) |

## Quick start

[Preview `gov-kr/benefit-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gov-kr%2Fbenefit-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-kr/benefit-detail", "svc_seq": "1000040"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
