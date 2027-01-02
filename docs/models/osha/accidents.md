# OSHA Accidents API: pricing, parameters and code examples

`osha/accidents` · data API · OSHA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/osha.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=osha%2Faccidents#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Fatality and injury history behind an inspection, typically an Accident or Fatality/catastrophe type.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=osha%2Faccidents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=osha%2Faccidents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osha/accidents", "activity_nr": "1794117.015"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('osha/accidents', {'activity_nr': '1794117.015'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("osha/accidents", {
  "activity_nr": "1794117.015"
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
	result, err := c.Run(ctx, "osha/accidents", sandbase.Params{
		"activity_nr": "1794117.015",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/osha/accidents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `activity_nr` | string | yes | OSHA activity number as DOL's bulk data stores it (347941171) or the inspection number an IMIS page shows (1794117.015 or 1794117). Pattern: ^[0-9]{1,12}(\.[0-9]{3})?$.  |

## Details

This API returns OSHA accident investigation records linked to a specific workplace inspection. It provides incident narratives, event dates, fatality flags, and demographic and clinical details for each injured worker. Requests require a single OSHA activity or IMIS inspection number.

### Use cases

- Reviewing workplace injury details and fatality histories linked to an enforcement inspection.
- Analyzing injury classifications, hospitalizations, and affected body parts for specific workplace incidents.
- Retrieving OSHA narrative abstracts and descriptive keywords for safety incident case studies.
- Checking employee demographic profiles and task assignment statuses at the time of an industrial accident.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/osha/accidents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"activity_nr": "343778817"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_nr` | string | Yes | OSHA activity number as DOL's bulk data stores it (347941171) or the inspection number an IMIS page shows (1794117.015 or 1794117). Pattern: ^[0-9]{1,12}(\.[0-9]{3})?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accidents": [
    {
      "abstract": "At 2:30 p.m. on January 31, 2019, an employee was loading the brass shells ontothe conveyor of the shredder machine and several became stuck under a roller.T...",
      "description": "Employee fractures arm when caught by shredder conveyor belt",
      "event_date": "2019-01-31",
      "fatality": false,
      "imis_url": "https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=221135536",
      "injuries": [
        {
          "age": "41",
          "degree": "Hospitalized",
          "environmental_factor_code": null,
          "event_type_code": "2",
          "fall_distance_ft": null,
          "fall_height_ft": null,
          "hazardous_substance": null,
          "human_factor_code": null,
          "injury_line_nr": "1",
          "nature_of_injury_code": null,
          "occupation_code": "779",
          "part_of_body_code": null,
          "sex": "M",
          "source_of_injury_code": null,
          "task_regularly_assigned": false
        }
      ],
      "keywords": [
        "Arm"
      ],
      "report_id": "0626700",
      "summary_nr": "221135536"
    }
  ],
  "activity_nr": "343778817",
  "attribution": "Source: U.S. Department of Labor, OSHA",
  "establishment_name": "C&Y GLOBAL INC.",
  "imis_inspection_nr": "1377881",
  "imis_url": "https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1377881.015",
  "index": {
    "age_hours": 539,
    "built_at": "2026-12-05T20:03:37Z",
    "contract": "osha-index/v1",
    "source_last_modified": "2026-12-04T11:00:58Z",
    "stale": true,
    "vintage": "2026-12-05"
  },
  "notice": "U.S. Department of Labor public enforcement data (public domain), rebuilt daily from data.dol.gov bulk files; not an official DOL or OSHA service and implies...",
  "observed_at_ms": 1798441674993,
  "schema_version": "1.0.0",
  "source_urls": [
    "https://data.dol.gov/data-catalog/OSHA/accident/OSHA_accident.zip"
  ],
  "total_count": 1,
  "upstream_requests": 7,
  "warnings": [
    "the OSHA index was built 2026-12-05T20:03:37Z (vintage 2026-12-05); DOL reissues the source daily, so recent changes may be missing"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `activity_nr` | The unique OSHA activity identifier for the inspection as stored in federal records. |
| `accidents[].event_date` | The date when the accident occurred, formatted as YYYY-MM-DD. |
| `accidents[].fatality` | A boolean flag indicating whether the accident resulted in a worker fatality. |
| `accidents[].abstract` | The full text summary narrative describing the circumstances and progression of the accident. |
| `accidents[].keywords[]` | Standardized classification keywords describing the equipment, body parts, or mechanics involved in the incident. |
| `accidents[].injuries[].degree` | The severity level of the worker's injury, such as 'Hospitalized'. |
| `accidents[].injuries[].age` | The age of the injured employee in years, returned as a string. |
| `accidents[].injuries[].task_regularly_assigned` | A boolean indicating whether the employee was performing their routinely assigned job duties when injured. |

### Notes

- The `activity_nr` parameter accepts either an internal OSHA activity number (e.g., '343778817') or an IMIS inspection number with or without a decimal suffix (e.g., '1377881.015' or '1377881').
- Many injury classification fields such as `part_of_body_code`, `nature_of_injury_code`, or fall heights return `null` if the investigating officer did not report specific codes.
- To review full violation and penalty records associated with the same incident, query [osha/inspection](inspection.md) or [osha/citations](citations.md).
- Data comes from OSHA enforcement data and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/osha/accidents.json`](../../../catalog/models/osha/accidents.json) · Store page: https://www.sandbase.ai/model/osha/accidents
