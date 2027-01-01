# NHTSA vPIC Batch VIN Decoder API: pricing, parameters and code examples

`vpic-nhtsa-dot/decode-vin-batch` · data API · NHTSA vPIC · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nhtsa-vpic.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Fdecode-vin-batch#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Bulk inventory or fleet intake.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vpic-nhtsa-dot%2Fdecode-vin-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vpic-nhtsa-dot%2Fdecode-vin-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vpic-nhtsa-dot/decode-vin-batch", "vins": [{"vin": "1HGCM82633A004352"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vpic-nhtsa-dot/decode-vin-batch', {'vins': [{'vin': '1HGCM82633A004352'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vpic-nhtsa-dot/decode-vin-batch", {
  "vins": [
    {
      "vin": "1HGCM82633A004352"
    }
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "vpic-nhtsa-dot/decode-vin-batch", sandbase.Params{
		"vins": []any{map[string]any{
			"vin": "1HGCM82633A004352",
		}},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vpic-nhtsa-dot/decode-vin-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vins` | array | yes | Vins.  |

## Details

Decode up to 50 VINs in one vPIC request (DecodeVINValuesBatch). Each VIN may carry its own model year. Records come back in input order with the same fields as decode_vin; a VIN vPIC could not attribute to any manufacturer stays in the list with `decoded: false` and its error codes.

### When to use

Bulk inventory or fleet intake. NHTSA asks that large batches run at night US Eastern time or on weekends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vpic-nhtsa-dot/decode-vin-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vins": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vins` | array<string> | Yes | Vins. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "decoded_count": 2,
  "observed_at_ms": 1790269130147,
  "requested": 2,
  "vehicles": [
    {
      "additional_error_text": null,
      "api_url": "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVINValuesBatch/",
      "attributes": {
        "AirBagLocCurtain": "1st and 2nd Rows",
        "AirBagLocFront": "1st Row (Driver and Passenger)",
        "AirBagLocSide": "1st Row (Driver and Passenger)",
        "BedType": "Not Applicable",
        "BodyCabType": "Not Applicable",
        "BodyClass": "Coupe",
        "BusFloorConfigType": "Not Applicable",
        "BusType": "Not Applicable",
        "CustomMotorcycleType": "Not Applicable",
        "DisplacementCC": "2998.832712",
        "DisplacementCI": "183",
        "DisplacementL": "2.998832712",
        "Doors": "2",
        "EngineConfiguration": "V-Shaped",
        "EngineCylinders": "6",
        "EngineHP": "240",
        "EngineModel": "J30A4",
        "ErrorCode": "0",
        "ErrorText": "0 - VIN decoded clean. Check Digit (9th position) is correct",
        "FuelTypePrimary": "Gasoline",
        "GVWR": "Class 1C: 4,001 - 5,000 lb (1,814 - 2,268 kg)",
        "GVWR_to": "Class 1: 6,000 lb or less (2,722 kg or less)",
        "Make": "HONDA",
        "MakeID": "474",
        "Manufacturer": "AMERICAN HONDA MOTOR CO., INC.",
        "ManufacturerId": "988",
        "Model": "Accord",
        "ModelID": "1861",
        "ModelYear": "2003",
        "MotorcycleChassisType": "Not Applicable",
        "MotorcycleSuspensionType": "Not Applicable",
        "OtherRestraintSystemInfo": "Seat Belt (Rr center position)",
        "PlantCity": "MARYSVILLE",
        "PlantCountry": "UNITED STATES (USA)",
        "PlantState": "OHIO",
        "SeatBeltsAll": "Manual",
        "TrailerBodyType": "Not Applicable",
        "TrailerType": "Not Applicable",
        "TransmissionSpeeds": "5",
        "TransmissionStyle": "Automatic"
      },
      "base_price": null,
      "battery_kwh": null,
      "body_cab_type": "Not Applicable",
      "body_class": "Coupe",
      "decoded": true,
      "decoded_clean": true,
      "destination_market": null,
      "displacement_cc": "2998.832712",
      "displacement_l": "2.998832712",
      "doors": "2",
      "drive_type": null,
      "electrification_level": null,
      "engine_configuration": "V-Shaped",
      "engine_cylinders": "6",
      "engine_hp": "240",
      "engine_kw": null,
      "engine_manufacturer": null,
      "engine_model": "J30A4",
      "error_codes": [
        "0"
      ],
      "error_text": "0 - VIN decoded clean. Check Digit (9th position) is correct",
      "fuel_type_primary": "Gasoline",
      "fuel_type_secondary": null,
      "gvwr": "Class 1C: 4,001 - 5,000 lb (1,814 - 2,268 kg)",
      "make": "HONDA",
      "make_id": 474,
      "manufacturer": "AMERICAN HONDA MOTOR CO., INC.",
      "manufacturer_id": 988,
      "model": "Accord",
      "model_id": 1861,
      "model_year": 2003,
      "ncsa_body_type": null,
      "ncsa_make": null,
      "ncsa_model": null,
      "plant_city": "MARYSVILLE",
      "plant_company_name": null,
      "plant_country": "UNITED STATES (USA)",
      "plant_state": "OHIO"
    }
  ]
}
```

### Notes

- Data comes from NHTSA vPIC vehicle decoder and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vpic-nhtsa-dot/decode-vin-batch.json`](../../../catalog/models/vpic-nhtsa-dot/decode-vin-batch.json) · Store page: https://www.sandbase.ai/model/vpic-nhtsa-dot/decode-vin-batch
