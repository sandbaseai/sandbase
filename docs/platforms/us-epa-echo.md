# US EPA ECHO API: 7 endpoints with pricing and code examples

Call 7 US EPA ECHO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`echo-epa/enforcement-cases-enforcement-case`](../models/echo-epa/enforcement-cases-enforcement-case.md) | After search_enforcement_cases or facility_report: what a case was about, who was named, what the settlement required. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Fenforcement-cases-enforcement-case#inspect) |
| [`echo-epa/enforcement-cases-search-enforcement-cases`](../models/echo-epa/enforcement-cases-search-enforcement-cases.md) | Due diligence on a company or supplier: has EPA or a state taken it to court or issued a penalty order, under which law, and how much it… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Fenforcement-cases-search-enforcement-cases#inspect) |
| [`echo-epa/facilities-facility-report`](../models/echo-epa/facilities-facility-report.md) | After search_facilities, or when a user names a plant or permit: what inspectors found, which penalties were paid, whether it is in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Ffacilities-facility-report#inspect) |
| [`echo-epa/facilities-search-facilities`](../models/echo-epa/facilities-search-facilities.md) | Find facilities near a place or in an industry and screen their environmental compliance; resolve a company's plants to FRS registry ids… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Ffacilities-search-facilities#inspect) |
| [`echo-epa/water-systems-records-get`](../models/echo-epa/water-systems-records-get.md) | Look up public water system or geographic records with decoded SDWA values and operational details by supplying a PWSID or GEO_ID and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Fwater-systems-records-get#inspect) |
| [`echo-epa/water-systems-records-list`](../models/echo-epa/water-systems-records-list.md) | To collect every public water system (or its geographic/service areas or system-search summary) of one state from one publication; follow… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Fwater-systems-records-list#inspect) |
| [`echo-epa/water-systems-source-status`](../models/echo-epa/water-systems-source-status.md) | Before a listing run, to see whether the publication changed; or to get the URL and size of a national file this program does not read. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=echo-epa%2Fwater-systems-source-status#inspect) |

## Quick start

[Preview `echo-epa/enforcement-cases-enforcement-case` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=echo-epa%2Fenforcement-cases-enforcement-case) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "echo-epa/enforcement-cases-enforcement-case", "case_number": "03-1999-0365"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
