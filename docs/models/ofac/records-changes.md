# OFAC Sanctions Records Changes API: pricing, parameters and code examples

`ofac/records-changes` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Apply OFAC's own change history publication by publication instead of diffing snapshots.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "counts": {
    "elements": {
      "add": 5,
      "remove": 0,
      "update": 0
    },
    "entities": {
      "add": 5,
      "remove": 0,
      "update": 0
    }
  },
  "delta_name": "2026-10-02_delta.xml",
  "observed_at_ms": 1797196989728,
  "publication_id": 1045,
  "publication_type": "Standard Action",
  "published_at": "2026-10-02T00:00:00-04:00",
  "records": [
    {
      "action": "add",
      "changes": [],
      "record": {
        "addresses": [
          {
            "address_id": 88503,
            "city": null,
            "country": null,
            "lines": [
              "Mailbox 5151"
            ],
            "other_parts": [
              {
                "type": "REGION",
                "value": "Gaza"
              }
            ],
            "postal_code": null,
            "state_province": null
          }
        ],
        "birth_dates": [
          {
            "approximate": false,
            "from": "1981-05-12",
            "is_range": false,
            "to": "1981-05-12",
            "value": "12 May 1981"
          }
        ],
        "birth_places": [],
        "citizenships": [],
        "delisted": null,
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
            "issuing_country": "Palestinian",
            "issuing_location": null,
            "origin": "identity_document",
            "scheme": "National ID No.",
            "value": "909097131"
          }
        ],
        "identity_id": 49196,
        "legal_basis": [
          "Executive Order 13224 (Terrorism)"
        ],
        "listed_on": "2026-10-02",
        "lists": [
          {
            "listed_on": "2026-10-02",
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
            "name": "AL-ZAQ, Saleem Abdallah Saleem",
            "script": "Latin",
            "type": "primary"
          }
        ],
        "nationalities": [
          "Palestinian"
        ],
        "primary_name": "AL-ZAQ, Saleem Abdallah Saleem",
        "programs": [
          "SDGT"
        ],
        "publication_id": 1045,
        "relationships": [
          {
            "related_entity_id": 4695,
            "related_name": "HAMAS",
            "type": "Acting for or on behalf of"
          }
        ],
        "remarks": null,
        "retrieved_at": "2026-12-13T21:23:08Z",
        "sanctions_types": [
          "Block"
        ],
        "source_id": 57717,
        "source_record_id": "ofac:57717",
        "source_url": "https://sanctionslistservice.ofac.treas.gov/entities/57717",
        "un_reference": null
      },
      "source_id": 57717,
      "source_record_id": "ofac:57717"
    }
  ],
  "retrieved_at": "2026-12-13T21:23:08Z",
  "source_url": "https://sanctionslistservice.ofac.treas.gov/changes/1045"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/records-changes.json`](../../../catalog/models/ofac/records-changes.json) · Store page: https://www.sandbase.ai/model/ofac/records-changes
