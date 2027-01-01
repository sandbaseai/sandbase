# Vehicle Data API: 19 endpoints with pricing and code examples

Call 19 Vehicle Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Vehicle Data in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Vehicle%20Data%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vehicle-data/complaint-stats`](../models/vehicle-data/complaint-stats.md) | List aggregated safety complaints, crashes, fires, injuries, and fatalities grouped by vehicle make, model, or component. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fcomplaint-stats#inspect) |
| [`vehicle-data/complaints`](../models/vehicle-data/complaints.md) | List vehicle safety complaints filed by owners with NHTSA by make, model, model year, or component. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fcomplaints#inspect) |
| [`vehicle-data/dimensions`](../models/vehicle-data/dimensions.md) | Look up physical body dimensions and curb weights for vehicles by make and model year. Returns measurements such as length, width, height,… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fdimensions#inspect) |
| [`vehicle-data/investigations`](../models/vehicle-data/investigations.md) | List and search NHTSA vehicle defect investigations by investigation number, make, model, model year, or keyword. | [$0.072 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Finvestigations#inspect) |
| [`vehicle-data/makes`](../models/vehicle-data/makes.md) | List and search vehicle makes registered with the NHTSA, including passenger cars, motorcycles, and trailers. Filter results using… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmakes#inspect) |
| [`vehicle-data/manufacturer-detail`](../models/vehicle-data/manufacturer-detail.md) | Look up registration records, headquarters location, and supported vehicle categories for an automotive manufacturer using its name or ID. | [$0.002876 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmanufacturer-detail#inspect) |
| [`vehicle-data/manufacturer-wmis`](../models/vehicle-data/manufacturer-wmis.md) | List World Manufacturer Identifiers (WMIs) assigned to an automaker using a manufacturer name or ID. | [$0.003 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmanufacturer-wmis#inspect) |
| [`vehicle-data/manufacturers`](../models/vehicle-data/manufacturers.md) | List vehicle and equipment manufacturers registered with NHTSA for vehicles sold or registered in the United States. Filter results by… | [$0.288 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmanufacturers#inspect) |
| [`vehicle-data/models`](../models/vehicle-data/models.md) | List vehicle models associated with a specific manufacturer, with optional filters for model year and vehicle type. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fmodels#inspect) |
| [`vehicle-data/recall-detail`](../models/vehicle-data/recall-detail.md) | Look up detailed safety recall records by NHTSA campaign number, including defect descriptions, safety hazards, remedies, and impacted… | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Frecall-detail#inspect) |
| [`vehicle-data/recall-stats`](../models/vehicle-data/recall-stats.md) | Get aggregated safety recall statistics grouped by vehicle make, component, or model year for vehicles sold in the United States since 2010. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Frecall-stats#inspect) |
| [`vehicle-data/recalls`](../models/vehicle-data/recalls.md) | Search NHTSA safety recall campaigns for vehicles sold in the United States by make, model, model year, component, or campaign number. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Frecalls#inspect) |
| [`vehicle-data/safety-ratings`](../models/vehicle-data/safety-ratings.md) | List NHTSA 5-Star Safety Ratings, driver-assistance evaluations, and curb weights for vehicles sold in the United States. Filter results… | [$0.02302 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fsafety-ratings#inspect) |
| [`vehicle-data/vehicle-types`](../models/vehicle-data/vehicle-types.md) | List all registered vehicle classifications associated with a specified make name. Provide a manufacturer make to view categories such as… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvehicle-types#inspect) |
| [`vehicle-data/vehicle-variables`](../models/vehicle-data/vehicle-variables.md) | List vehicle specification attributes defined in the NHTSA dataset with optional filtering by group or keyword. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvehicle-variables#inspect) |
| [`vehicle-data/vin-batch-decode`](../models/vehicle-data/vin-batch-decode.md) | Decode up to 25 vehicle identification numbers simultaneously to retrieve technical specifications, safety equipment, and manufacturing… | [$0.018584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvin-batch-decode#inspect) |
| [`vehicle-data/vin-decode`](../models/vehicle-data/vin-decode.md) | Decode a 17-character or partial Vehicle Identification Number into vehicle specifications, including make, model, engine metrics, and… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvin-decode#inspect) |
| [`vehicle-data/vin-safety-summary`](../models/vehicle-data/vin-safety-summary.md) | Look up recall counts, owner complaints, defect investigations, and crash test ratings for a vehicle make, model, and year using a VIN. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fvin-safety-summary#inspect) |
| [`vehicle-data/wmi-decode`](../models/vehicle-data/wmi-decode.md) | Look up vehicle manufacturer details, vehicle types, and makes matching a World Manufacturer Identifier code. | [$0.003 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vehicle-data%2Fwmi-decode#inspect) |

## Quick start

[Preview `vehicle-data/complaint-stats` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vehicle-data%2Fcomplaint-stats) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vehicle-data/complaint-stats"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
