# OFAC Sanctions Entity API: pricing, parameters and code examples

`ofac/entity` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record instead of the HTML details page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/entity", "entity_id": "17250"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/entity', {'entity_id': '17250'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/entity", {
  "entity_id": "17250"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/entity", sandbase.Params{
	"entity_id": "17250",
})
```

Same call via the path form: `POST /v1/api/ofac/entity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | OFAC entity id as digits ('17250') or a pasted /entities/{id} or Details.aspx?id= URL.  |

## Details

Sanctions List Service Enhanced XML record of one entity (GET /entities/{id}, anonymous): identity id, entity type, remarks, sanctions lists with their publication dates, programs, sanctions types, legal authorities, every name with its alias type and script translations and name parts, addresses (country and typed parts), features (typed values, with date ranges where the feature is a date) and identity documents (type, number, validity, issuing country, dates). Dates are ISO as the service returns them. The service's data may include historically removed records and is for research, not transaction screening (its own warning). Fails with not_found when the service returns no entity for the id.

### When to use

You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record instead of the HTML details page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/entity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "17250"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | OFAC entity id as digits ('17250') or a pasted /entities/{id} or Details.aspx?id= URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "addresses": [
    {
      "address_id": 26288,
      "country": "Russia",
      "parts": [
        {
          "type": "ADDRESS1",
          "value": "2/3 Lakhtinsky Avenue"
        }
      ]
    }
  ],
  "data_as_of": "2026-12-13T16:23:09.0736504-05:00",
  "entity_id": 17250,
  "entity_type": "Entity",
  "features": [
    {
      "date_from": null,
      "date_to": null,
      "feature_id": 16147,
      "is_primary": true,
      "type": "Executive Order 13662 Directive Determination -",
      "value": "Subject to Directive 4"
    }
  ],
  "identity_documents": [
    {
      "document_id": 9668,
      "document_number": "00040778",
      "expiration_date": null,
      "is_valid": true,
      "issue_date": null,
      "issuing_country": "Russia",
      "type": "Government Gazette Number"
    }
  ],
  "identity_id": 8994,
  "legal_authorities": [
    "Executive Order 13662 (Ukraine)"
  ],
  "names": [
    {
      "alias_type": null,
      "is_low_quality": false,
      "is_primary": true,
      "name_id": 26547,
      "translations": [
        {
          "formatted_first_name": null,
          "formatted_full_name": "PUBLIC JOINT STOCK COMPANY GAZPROM",
          "formatted_last_name": "PUBLIC JOINT STOCK COMPANY GAZPROM",
          "is_primary": true,
          "name_parts": [
            {
              "type": "Entity Name",
              "value": "Public Joint Stock Company Gazprom"
            }
          ],
          "script": "Latin"
        }
      ]
    }
  ],
  "observed_at_ms": 1797196989360,
  "remarks": "For more information on directives, please visit the following link: http://www.treasury.gov/resource-center/sanctions/Programs/Pages/ukraine.aspx#directives.",
  "sanctions_lists": [
    {
      "date_published": "2014-09-12",
      "name": "Sectoral Sanctions Identifications List"
    }
  ],
  "sanctions_programs": [
    "UKRAINE-EO13662"
  ],
  "sanctions_types": [
    "13662 Sectoral Directive 4"
  ],
  "source_url": "https://sanctionslistservice.ofac.treas.gov/entities/17250"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/entity.json`](../../../catalog/models/ofac/entity.json) · Store page: https://www.sandbase.ai/model/ofac/entity
