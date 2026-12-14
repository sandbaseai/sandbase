# SAM.gov Exclusions Get API: pricing, parameters and code examples

`sam-gov/exclusions-get` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up one exclusion record, or check whether a registrant is excluded.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/exclusions-get"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/exclusions-get', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/exclusions-get", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/exclusions-get", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/exclusions-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `uei_sam` | string |  | Pattern: ^[A-Za-z0-9]{12}$.  |
| `cage_code` | string |  | Pattern: ^[A-Za-z0-9]{5}$.  |
| `sam_number` | string |  | Exclusion SAM Number (UUID). Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$.  |

## Details

One exclusion by SAM Number (the UUID in the extract's `SAM Number` column, served by SAM.gov's view-exclusion-details service), or every exclusion of a UEI or CAGE code (the v4 exclusions API, with the SAM Number resolved through the UI exclusion index). Same record shape as exclusions_list; the `source` field says which service answered.

### When to use

Look up one exclusion record, or check whether a registrant is excluded.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/exclusions-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | string | No | Pattern: ^[A-Za-z0-9]{5}$. |
| `sam_number` | string | No | Exclusion SAM Number (UUID). Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$. |
| `uei_sam` | string | No | Pattern: ^[A-Za-z0-9]{12}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "by": "sam_number",
  "count": 1,
  "records": [
    {
      "active_date": "1991-04-09",
      "additional_comments": null,
      "address": {
        "address_line1": "712 Camelot Dr.",
        "address_line2": null,
        "address_line3": null,
        "address_line4": null,
        "city": "College Park",
        "country_code": "USA",
        "state_or_province_code": "GA",
        "zip_code": "30349"
      },
      "cage_code": null,
      "classification": "Firm",
      "creation_date": "2012-07-27",
      "cross_reference": null,
      "ct_code": "R",
      "excluding_agency_code": null,
      "excluding_agency_name": "Department of Housing and Urban Development",
      "excluding_agency_org_id": "100000391",
      "exclusion_program": "Reciprocal",
      "exclusion_type": "Ineligible (Proceedings Complete)",
      "first_name": null,
      "is_fascsa_order": false,
      "last_name": null,
      "middle_name": null,
      "name": "Martin and Martin",
      "npi": "NA",
      "open_data_flag": null,
      "prefix": null,
      "publication_id": "view-exclusion-details/v3:2026-10-18",
      "record_status": "Active",
      "retrieved_at": "2026-10-18T22:35:02Z",
      "row_number": null,
      "sam_number": "bf32fd84-e837-4758-a315-4457e3ff5a15",
      "source": "view_exclusion_details_v3",
      "source_record_id": "bf32fd84-e837-4758-a315-4457e3ff5a15",
      "source_url": "https://sam.gov/api/prod/view-exclusion-details/v3/api/exclusion/bf32fd84-e837-4758-a315-4457e3ff5a15",
      "suffix": null,
      "termination_date": "Indefinite",
      "uei_sam": "S9AGLMTJ5LN1",
      "update_date": "2012-07-27"
    }
  ],
  "requested": "bf32fd84-e837-4758-a315-4457e3ff5a15",
  "retrieved_at": "2026-10-18T22:35:02Z",
  "source_url": "https://sam.gov/api/prod/view-exclusion-details/v3/api/exclusion/bf32fd84-e837-4758-a315-4457e3ff5a15"
}
```

### Notes

- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/exclusions-get.json`](../../../catalog/models/sam-gov/exclusions-get.json) · Store page: https://www.sandbase.ai/model/sam-gov/exclusions-get
