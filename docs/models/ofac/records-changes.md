# OFAC Sanctions Records Changes API: pricing, parameters and code examples

`ofac/records-changes` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Apply OFAC's own change history publication by publication instead of diffing snapshots.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/records-changes", "publication_id": "1045"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/records-changes', {'publication_id': '1045'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/records-changes", {
  "publication_id": "1045"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/records-changes", sandbase.Params{
	"publication_id": "1045",
})
```

Same call via the path form: `POST /v1/api/ofac/records-changes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `publication_id` | string | yes | publicationID (e.g. 1046) or a pasted /changes/{id} URL.  |

## Details

The publisher's delta for one publication (GET /changes/{publicationID}, a 302 to the DeltaFile 1.0 XML on S3; publication ids come from `publications` or `source_status`), parsed into records: entity@action `add` (a full record), `drop` (the record as it was, `delisted: true`) and, for an entity without an action attribute, `change` with the changed children listed in `changes` (element, id, action add / change / drop, value) and a partial record built from those children; fetch `records_get` for the full current record of an change. `counts` gives entity-level and element-level action totals (the element-level counts are the ones OFAC's delta statistics quote). Fails with not_found when the service has no delta for the id (it answers 400 'Could not retrieve delta').

### When to use

Apply OFAC's own change history publication by publication instead of diffing snapshots.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/records-changes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publication_id": "1045"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publication_id` | string | Yes | publicationID (e.g. 1046) or a pasted /changes/{id} URL. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "counts": {
    "elements": {
      "add": 0,
      "remove": 1,
      "update": 0
    },
    "entities": {
      "add": 0,
      "remove": 1,
      "update": 0
    }
  },
  "delta_name": "2026-10-14_delta.xml",
  "observed_at_ms": 1792279343976,
  "publication_id": 1050,
  "publication_type": "Standard Action",
  "published_at": "2026-10-14T00:00:00-04:00",
  "records": [
    {
      "action": "remove",
      "changes": [],
      "record": {
        "addresses": [
          {
            "address_id": 37998,
            "city": "El Valle, Libertador",
            "country": "Venezuela",
            "lines": [],
            "other_parts": [],
            "postal_code": null,
            "state_province": "Capital District"
          }
        ],
        "birth_dates": [
          {
            "approximate": false,
            "from": "1965-11-09",
            "is_range": false,
            "to": "1965-11-09",
            "value": "09 Nov 1965"
          }
        ],
        "birth_places": [],
        "citizenships": [
          "Venezuela"
        ],
        "delisted": true,
        "entity_type": "person",
        "entity_type_raw": "Individual",
        "extra": {
          "features": [
            {
              "date_from": null,
              "date_to": null,
              "is_primary": true,
              "type": "Gender",
              "value": "Male"
            }
          ]
        },
        "identifiers": [
          {
            "expiration_date": null,
            "is_valid": true,
            "issue_date": null,
            "issuing_country": "Venezuela",
            "issuing_location": null,
            "origin": "identity_document",
            "scheme": "Cedula No.",
            "value": "6823952"
          }
        ],
        "identity_id": 16782,
        "legal_basis": [
          "Executive Order 13692 (Venezuela)"
        ],
        "listed_on": "2018-09-25",
        "lists": [
          {
            "listed_on": "2018-09-25",
            "name": "SDN List"
          }
        ],
        "measures": [
          "asset_freeze"
        ],
        "names": [
          {
            "alias_type": null,
            "is_low_quality": false,
            "name": "RODRIGUEZ GOMEZ, Jorge Jesus",
            "script": "Latin",
            "type": "primary"
          }
        ],
        "nationalities": [],
        "primary_name": "RODRIGUEZ GOMEZ, Jorge Jesus",
        "programs": [
          "VENEZUELA"
        ],
        "publication_id": 1050,
        "relationships": [],
        "remarks": null,
        "retrieved_at": "2026-10-17T23:22:23Z",
        "sanctions_types": [
          "Block"
        ],
        "source_id": 25078,
        "source_record_id": "ofac:25078",
        "source_url": "https://sanctionslistservice.ofac.treas.gov/entities/25078",
        "un_reference": null
      },
      "source_id": 25078,
      "source_record_id": "ofac:25078"
    }
  ],
  "retrieved_at": "2026-10-17T23:22:23Z",
  "source_url": "https://sanctionslistservice.ofac.treas.gov/changes/1050"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/records-changes.json`](../../../catalog/models/ofac/records-changes.json) · Store page: https://www.sandbase.ai/model/ofac/records-changes
