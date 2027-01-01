# NYC Open Data API: 11 endpoints with pricing and code examples

Call 11 NYC Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-cityofnewyork-us/building-permits-contractor-activity`](../models/data-cityofnewyork-us/building-permits-contractor-activity.md) | Which contractors pull the most permits (or the largest jobs) in a borough, ZIP or trade over a period; or one contractor's permit totals… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fbuilding-permits-contractor-activity#inspect) |
| [`data-cityofnewyork-us/building-permits-get-permit`](../models/data-cityofnewyork-us/building-permits-get-permit.md) | After search_permits, or with a permit number from a DOB notice, to see the permit's renewals, expiry and every published column. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fbuilding-permits-get-permit#inspect) |
| [`data-cityofnewyork-us/building-permits-search-permits`](../models/data-cityofnewyork-us/building-permits-search-permits.md) | Permits at an NYC address, building (bin) or lot (parcel_id); permits pulled by a contractor; new permits in a ZIP or borough; or polling:… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fbuilding-permits-search-permits#inspect) |
| [`data-cityofnewyork-us/housing-court-evictions`](../models/data-cityofnewyork-us/housing-court-evictions.md) | Was anyone evicted at an NYC address, building (bin), lot (bbl) or unit; what happened under a housing court index number; recent… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fhousing-court-evictions#inspect) |
| [`data-cityofnewyork-us/housing-court-housing-litigations`](../models/data-cityofnewyork-us/housing-court-housing-litigations.md) | Has an NYC landlord or building been taken to housing court by HPD or its tenants (repairs, heat, harassment); every case against a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fhousing-court-housing-litigations#inspect) |
| [`data-cityofnewyork-us/property-records-acris-document`](../models/data-cityofnewyork-us/property-records-acris-document.md) | Who sold to whom, for how much, on which lots, for a document id returned by `acris_documents`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-acris-document#inspect) |
| [`data-cityofnewyork-us/property-records-acris-documents`](../models/data-cityofnewyork-us/property-records-acris-documents.md) | Sales and deed history, mortgages and other recorded instruments for a parcel by BBL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-acris-documents#inspect) |
| [`data-cityofnewyork-us/property-records-dob-permits`](../models/data-cityofnewyork-us/property-records-dob-permits.md) | Construction, alteration, plumbing or demolition permit history for a building once you have its BIN (from `resolve_address`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-dob-permits#inspect) |
| [`data-cityofnewyork-us/property-records-dob-violations`](../models/data-cityofnewyork-us/property-records-dob-violations.md) | Open or resolved DOB violations, ECB/OATH summonses and outstanding penalties for a building by BIN. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-dob-violations#inspect) |
| [`data-cityofnewyork-us/property-records-property`](../models/data-cityofnewyork-us/property-records-property.md) | Owner of record, lot and building facts, assessed value or zoning for a parcel once you have its BBL (from `resolve_address`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-property#inspect) |
| [`data-cityofnewyork-us/property-records-resolve-address`](../models/data-cityofnewyork-us/property-records-resolve-address.md) | First step for any 'who owns / what was filed at <address>' question: turn the address into a BBL (for `property`, `acris_documents`) and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-resolve-address#inspect) |

## Quick start

[Preview `data-cityofnewyork-us/building-permits-contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-cityofnewyork-us%2Fbuilding-permits-contractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-cityofnewyork-us/building-permits-contractor-activity"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
