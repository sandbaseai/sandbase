# OFAC Sanctions Record API: pricing, parameters and code examples

`ofac/record` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool shows it.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/record", "entity_id": "17250"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/record', {'entity_id': '17250'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/record", {
  "entity_id": "17250"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/record", sandbase.Params{
	"entity_id": "17250",
})
```

Same call via the path form: `POST /v1/api/ofac/record` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | OFAC entity id as digits ('17250') or a pasted Details.aspx?id= URL.  |

## Details

The Sanctions List Search Details page of one OFAC record (Details.aspx?id=): type, list, name (entity name, or last and first name for individuals), title, nationality, citizenship, date and place of birth, programs, remarks, any further labelled field the page shows (vessel and aircraft layouts), the identifications table (type, ID number, country, issue and expire dates; also features such as secondary sanctions risk and directive determinations), the aliases table and the addresses table. Dates are kept as printed ('19 Jan 1960'). Fails with not_found when the site redirects an unknown id to its error page.

### When to use

You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool shows it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/record" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "17250"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | OFAC entity id as digits ('17250') or a pasted Details.aspx?id= URL. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "addresses": [
    {
      "address": "Calle 49 A Nro. 3626; Playa",
      "city": "Havana",
      "country": "Cuba",
      "postal_code": null,
      "state_province": null
    }
  ],
  "aliases": [
    {
      "category": "strong",
      "name": "RODRIGUEZ LOPEZ-CALLEJAS, Luis Alberto",
      "type": "a.k.a."
    }
  ],
  "citizenship": null,
  "date_of_birth": "19 Jan 1960",
  "detail_url": "https://sanctionssearch.ofac.treas.gov/Details.aspx?id=30042",
  "entity_id": 30042,
  "first_name": "Luis Alberto",
  "identifications": [
    {
      "country": "Cuba",
      "expire_date": "23 Jan 2029",
      "id_number": "A009956",
      "issue_date": "23 Jan 2017",
      "type": "Passport"
    }
  ],
  "last_name": "RODRIGUEZ LOPEZ-CALLEJA",
  "list": "SDN",
  "name": "RODRIGUEZ LOPEZ-CALLEJA, Luis Alberto",
  "nationality": "Cuba",
  "non_sdn_list_updated": "9/14/2026 2:35:42 PM",
  "observed_at_ms": 1791163797641,
  "other_fields": [],
  "place_of_birth": "Cuba",
  "programs": [
    "CUBA"
  ],
  "remarks": null,
  "sdn_list_updated": "10/2/2026 11:55:41 AM",
  "title": null,
  "type": "Individual"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/record.json`](../../../catalog/models/ofac/record.json) · Store page: https://www.sandbase.ai/model/ofac/record
