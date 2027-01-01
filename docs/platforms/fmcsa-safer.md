# FMCSA SAFER API: 6 endpoints with pricing and code examples

Call 6 FMCSA SAFER endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`safer-fmcsa-dot/get-carrier-snapshot`](../models/safer-fmcsa-dot/get-carrier-snapshot.md) | You have a USDOT or MC/MX number (from search_carriers, search_sms_carriers or elsewhere) and need the carrier's registration, fleet and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=safer-fmcsa-dot%2Fget-carrier-snapshot#inspect) |
| [`safer-fmcsa-dot/get-sms-overview`](../models/safer-fmcsa-dot/get-sms-overview.md) | You have a USDOT number and need the SMS safety performance view (BASICs, investigations, inspection and crash breakdown) rather than… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=safer-fmcsa-dot%2Fget-sms-overview#inspect) |
| [`safer-fmcsa-dot/get-sms-safety-records`](../models/safer-fmcsa-dot/get-sms-safety-records.md) | You need the individual inspections, violations or crashes behind a carrier's SMS totals. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=safer-fmcsa-dot%2Fget-sms-safety-records#inspect) |
| [`safer-fmcsa-dot/search-carriers`](../models/safer-fmcsa-dot/search-carriers.md) | You know (part of) a motor carrier's name and need its USDOT number before calling get_carrier_snapshot, get_sms_overview or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=safer-fmcsa-dot%2Fsearch-carriers#inspect) |
| [`safer-fmcsa-dot/search-sms-carriers`](../models/safer-fmcsa-dot/search-sms-carriers.md) | You want a listing with fleet size and safety totals per carrier, or more than SAFER's 500-match cap allows, and want to page through it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=safer-fmcsa-dot%2Fsearch-sms-carriers#inspect) |
| [`safer-fmcsa-dot/suggest-sms-carrier-names`](../models/safer-fmcsa-dot/suggest-sms-carrier-names.md) | You have a partial carrier name and want the spellings SMS knows before searching. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=safer-fmcsa-dot%2Fsuggest-sms-carrier-names#inspect) |

## Quick start

[Preview `safer-fmcsa-dot/get-carrier-snapshot` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=safer-fmcsa-dot%2Fget-carrier-snapshot) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "safer-fmcsa-dot/get-carrier-snapshot", "usdot_number": "53467"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
