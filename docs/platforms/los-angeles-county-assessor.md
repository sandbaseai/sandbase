# Los Angeles County Assessor API: 6 endpoints with pricing and code examples

Call 6 Los Angeles County Assessor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`portal-assessor-lacounty/get-parcel`](../models/portal-assessor-lacounty/get-parcel.md) | Look up classification, lot size / acreage, assessed values and building characteristics for a known AIN or APN. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fget-parcel#inspect) |
| [`portal-assessor-lacounty/get-parcel-assessment-history`](../models/portal-assessor-lacounty/get-parcel-assessment-history.md) | Year-by-year assessed values and the reasons they changed (transfer, new construction, CPI, decline in value). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fget-parcel-assessment-history#inspect) |
| [`portal-assessor-lacounty/get-parcel-change-history`](../models/portal-assessor-lacounty/get-parcel-change-history.md) | Trace how a parcel was created or deleted and which AIN replaced it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fget-parcel-change-history#inspect) |
| [`portal-assessor-lacounty/get-parcel-geometry`](../models/portal-assessor-lacounty/get-parcel-geometry.md) | Parcel outline, gross area and perimeter, centroid, and map book/page ids for an AIN; the geometric complement to `get_parcel`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fget-parcel-geometry#inspect) |
| [`portal-assessor-lacounty/get-parcel-ownership-history`](../models/portal-assessor-lacounty/get-parcel-ownership-history.md) | Sales and transfer dates and prices for a parcel; find when the current base year was set. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fget-parcel-ownership-history#inspect) |
| [`portal-assessor-lacounty/search-parcels`](../models/portal-assessor-lacounty/search-parcels.md) | Find the AIN(s) for a street address or a tract/lot legal description before calling the parcel detail and history functions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fsearch-parcels#inspect) |

## Quick start

[Preview `portal-assessor-lacounty/get-parcel` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=portal-assessor-lacounty%2Fget-parcel) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "portal-assessor-lacounty/get-parcel", "ain": "https://portal.assessor.lacounty.gov/parceldetail/3061012028"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
