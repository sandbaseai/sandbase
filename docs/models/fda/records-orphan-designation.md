# FDA Records Orphan Designation API: pricing, parameters and code examples

`fda/records-orphan-designation` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get a clean record for a pasted OOPD page (detailedIndex.cfm?cfgridkey=...) or re-read a designation found with orphan_designations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-orphan-designation", "designation_id": "707019"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-orphan-designation', {'designation_id': '707019'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-orphan-designation", {
  "designation_id": "707019"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-orphan-designation", sandbase.Params{
	"designation_id": "707019",
})
```

Same call via the path form: `POST /v1/api/fda/records-orphan-designation` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `designation_id` | string | yes | OOPD key (cfgridkey), e.g. 825421, or the detail-page URL https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=825421. An unknown key is not_found. Pattern: ^…  |

## Details

Read one FDA orphan drug designation by its OOPD key or a pasted OOPD detail-page URL, with the fields orphan_designations returns: designation and date, sponsor and country, status, withdrawal date and every orphan approval with approved indication and exclusivity end date.

### When to use

Get a clean record for a pasted OOPD page (detailedIndex.cfm?cfgridkey=...) or re-read a designation found with orphan_designations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-orphan-designation" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"designation_id": "707019"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `designation_id` | string | Yes | OOPD key (cfgridkey), e.g. 825421, or the detail-page URL https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=825421. An unknown key is not_found. Pattern: ^ *([0-9]{1,9}/https?://(www\.)?accessdata\.fda\.gov/scripts/opdlisting/oopd/detailed[Ii]ndex\.cfm\?.*) *$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "approvals": [
    {
      "approval_date": "2021-05-28",
      "approved_indication": "Treatment of adults with previously treated, unresectable locally advanced or metastatic cholangiocarcinoma with a fibroblast growth factor receptor 2 (FGFR2...",
      "exclusivity_end_date": "2023-08-04",
      "exclusivity_protected_indication": null,
      "generic_name": "infigratinib",
      "trade_name": "Truseltiq"
    }
  ],
  "designation": "Treatment of cholangiocarcinoma",
  "designation_date": "2019-09-11",
  "designation_id": "707019",
  "generic_name": "infigratinib",
  "observed_at_ms": 1797196922474,
  "source_url": "https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=707019",
  "sponsor": "QED Therapeutics, Inc.",
  "sponsor_country": "United States",
  "status": "withdrawn_or_revoked",
  "trade_name": "Truseltiq",
  "withdrawn_or_revoked_date": "2023-08-04"
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-orphan-designation.json`](../../../catalog/models/fda/records-orphan-designation.json) · Store page: https://www.sandbase.ai/model/fda/records-orphan-designation
