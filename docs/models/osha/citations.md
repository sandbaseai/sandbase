# OSHA Citations API: pricing, parameters and code examples

`osha/citations` · data API · OSHA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/osha.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=osha%2Fcitations#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Penalty and violation history for an activity number from establishment_search or inspection.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=osha%2Fcitations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=osha%2Fcitations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osha/citations", "activity_nr": "1794117.015"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('osha/citations', {'activity_nr': '1794117.015'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("osha/citations", {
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
	result, err := c.Run(ctx, "osha/citations", sandbase.Params{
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

Same call via the path form: `POST /v1/api/osha/citations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `activity_nr` | string | yes | OSHA activity number as DOL's bulk data stores it (347941171) or the inspection number an IMIS page shows (1794117.015 or 1794117). Pattern: ^[0-9]{1,12}(\.[0-9]{3})?$.  |
| `include_deleted` | boolean |  | Also list items DOL flags as deleted. Default false.  |

## Details

This API retrieves citation and violation records for a specific OSHA inspection using its activity number. It returns standard citation details, violation severity classifications, abatement deadlines, initial and current penalties, and penalty adjustment event histories. Optional inclusion of deleted items is supported via a request parameter.

### Use cases

- Verify the final penalty amounts and settlement adjustments resulting from an OSHA inspection.
- Track which safety standards were cited and whether abatement was confirmed by the required deadline.
- Audit an employer's compliance history for repeated, serious, or willful violations across historical inspections.
- Retrieve failure-to-abate records and contest dates for active workplace safety legal proceedings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/osha/citations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"activity_nr": "343778817"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_nr` | string | Yes | OSHA activity number as DOL's bulk data stores it (347941171) or the inspection number an IMIS page shows (1794117.015 or 1794117). Pattern: ^[0-9]{1,12}(\.[0-9]{3})?$. |
| `include_deleted` | boolean | No | Also list items DOL flags as deleted. Default false. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "activity_nr": "343778817",
  "attribution": "Source: U.S. Department of Labor, OSHA",
  "citations": [
    {
      "abatement_complete": "2",
      "abatement_due_date": "2019-05-24",
      "citation_id": "01001",
      "citation_number": "01",
      "citation_type": "S",
      "citation_type_label": "Serious",
      "contest_date": null,
      "current_penalty": "3182.40",
      "deleted": false,
      "emphasis": null,
      "employees_exposed": "1",
      "failure_to_abate": {
        "contest_date": null,
        "final_order_date": null,
        "inspection_nr": null,
        "issuance_date": null,
        "penalty": "0.00"
      },
      "final_order_date": "2019-05-30",
      "gravity": "10",
      "group": null,
      "hazard_category": null,
      "hazardous_substances": [],
      "history": [
        {
          "abatement_date": "2019-05-24",
          "date": "2019-05-07",
          "event": "Z",
          "fta_inspection_nr": null,
          "kind": "penalty",
          "penalty": "5304",
          "violation_type": "S"
        }
      ],
      "initial_penalty": "5304.00",
      "instances": "1",
      "issuance_date": "2019-05-07",
      "item": "001",
      "latest_event": {
        "abatement_date": "2019-05-24",
        "date": "2019-05-30",
        "event": "I",
        "fta_inspection_nr": null,
        "kind": "penalty",
        "penalty": "3182.4",
        "violation_type": "S"
      },
      "raw": {
        "abate_complete": "2",
        "abate_date": "2019-05-24",
        "activity_nr": "343778817",
        "citation_id": "01001",
        "contest_date": null,
        "current_penalty": "3182.40",
        "delete_flag": null,
        "emphasis": null,
        "final_order_date": "2019-05-30",
        "fta_contest_date": null,
        "fta_final_order_date": null,
        "fta_insp_nr": null,
        "fta_issuance_date": null,
        "fta_penalty": "0.00",
        "gravity": "10",
        "hazcat": null,
        "hazsub1": null,
        "hazsub2": null,
        "hazsub3": null,
        "hazsub4": null,
        "hazsub5": null,
        "initial_penalty": "5304.00",
        "issuance_date": "2019-05-07",
        "load_dt": "2026-12-04",
        "nr_exposed": "1",
        "nr_instances": "1",
        "rec": null,
        "standard": "19100212 A01",
        "viol_type": "S"
      },
      "related_event_code": null,
      "standard_cited": "19100212 A01"
    }
  ],
  "deleted_items": 0,
  "establishment_name": "C&Y GLOBAL INC.",
  "imis_inspection_nr": "1377881",
  "imis_url": "https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1377881.015",
  "include_deleted": false,
  "index": {
    "age_hours": 539,
    "built_at": "2026-12-05T20:03:37Z",
    "contract": "osha-index/v1",
    "source_last_modified": "2026-12-04T11:00:58Z",
    "stale": true,
    "vintage": "2026-12-05"
  },
  "notice": "U.S. Department of Labor public enforcement data (public domain), rebuilt daily from data.dol.gov bulk files; not an official DOL or OSHA service and implies...",
  "observed_at_ms": 1798441676062,
  "schema_version": "1.0.0",
  "source_urls": [
    "https://data.dol.gov/data-catalog/OSHA/violation/OSHA_violation.zip"
  ],
  "summary": {
    "by_type": {
      "other": 1,
      "repeat": 0,
      "serious": 1,
      "unclassified": 0,
      "willful": 0
    },
    "citation_items": 2,
    "currency": "USD",
    "current_penalty_total": "5076.90",
    "initial_penalty_total": "9093.00"
  },
  "upstream_requests": 7,
  "warnings": [
    "the OSHA index was built 2026-12-05T20:03:37Z (vintage 2026-12-05); DOL reissues the source daily, so recent changes may be missing"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `activity_nr` | The unique OSHA activity identifier for the inspection as stored in Department of Labor records. |
| `citations[].citation_number` | Two-digit string identifying the specific citation group within the inspection. |
| `citations[].citation_type_label` | Classification of the violation severity, such as Serious, Willful, Repeat, or Other. |
| `citations[].standard_cited` | The specific OSHA regulatory safety standard or code alleged to have been violated. |
| `citations[].initial_penalty` | The original proposed penalty amount for the citation item in USD. |
| `citations[].current_penalty` | The final or adjusted penalty amount currently assessed for the violation in USD. |
| `citations[].abatement_due_date` | The date by which the cited employer was required to correct the hazard, in YYYY-MM-DD format, or null. |
| `citations[].history[].event` | Single-character status code representing a penalty or status modification event in the citation lifecycle. |
| `summary.current_penalty_total` | Total sum of current assessed penalties across all citations for the inspection in USD. |
| `deleted_items` | Count of citation items removed or marked as deleted by the Department of Labor. |

### Notes

- The activity_nr parameter accepts either a standard 9-digit OSHA activity number (e.g., '343778817') or an IMIS inspection number with optional decimal suffix (e.g., '1377881' or '1377881.015').
- Items flagged by the Department of Labor as deleted are omitted by default unless include_deleted is set to true.
- You can obtain valid inspection and activity numbers using [osha/establishment-search](establishment-search.md) or look up complete site details via [osha/inspection](inspection.md).
- Data comes from OSHA enforcement data and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/osha/citations.json`](../../../catalog/models/osha/citations.json) · Store page: https://www.sandbase.ai/model/osha/citations
