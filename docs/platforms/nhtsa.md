# NHTSA API: 9 endpoints with pricing and code examples

Call 9 NHTSA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nhtsa/car-seat-inspection-stations`](../models/nhtsa/car-seat-inspection-stations.md) | Find where a parent can have a child seat installation checked near a ZIP, or list a state's stations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fcar-seat-inspection-stations#inspect) |
| [`nhtsa/complaint`](../models/nhtsa/complaint.md) | You have an odi_number from vehicle_complaints and need that single record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fcomplaint#inspect) |
| [`nhtsa/decode-vin`](../models/nhtsa/decode-vin.md) | You have a VIN and need the NHTSA vehicle_id(s) to pull recalls or complaints, or the decoded year/make/model. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fdecode-vin#inspect) |
| [`nhtsa/recall-campaign`](../models/nhtsa/recall-campaign.md) | Look up recall campaign details by campaign number to get safety consequences, remedy instructions, affected vehicle models, and PDF… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Frecall-campaign#inspect) |
| [`nhtsa/safety-ratings`](../models/nhtsa/safety-ratings.md) | Crash-test ratings for a year/make/model, or for the ncap_id returned by search_vehicles or decode_vin. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fsafety-ratings#inspect) |
| [`nhtsa/search-vehicles`](../models/nhtsa/search-vehicles.md) | Find the NHTSA vehicle_id for a year/make/model when you do not have a VIN, or list every trim/series variant. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fsearch-vehicles#inspect) |
| [`nhtsa/vehicle-complaints`](../models/nhtsa/vehicle-complaints.md) | Review owner-reported problems for a year/make/model; pass next_offset to continue. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fvehicle-complaints#inspect) |
| [`nhtsa/vehicle-options`](../models/nhtsa/vehicle-options.md) | Build a valid model_year/make/model before calling the recall or complaint functions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fvehicle-options#inspect) |
| [`nhtsa/vehicle-recalls`](../models/nhtsa/vehicle-recalls.md) | Dealer service or compliance lookups of recall campaigns for a year/make/model or a vehicle_id from decode_vin or search_vehicles. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nhtsa%2Fvehicle-recalls#inspect) |

## Quick start

[Preview `nhtsa/car-seat-inspection-stations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nhtsa%2Fcar-seat-inspection-stations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nhtsa/car-seat-inspection-stations", "zip": "63640"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
