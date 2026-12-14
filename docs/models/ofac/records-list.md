# OFAC Sanctions Records List API: pricing, parameters and code examples

`ofac/records-list` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Collect the whole SDN or Consolidated list record by record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/records-list", "list": "sdn"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/records-list', {'list': 'sdn'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/records-list", {
  "list": "sdn"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/records-list", sandbase.Params{
	"list": "sdn",
})
```

Same call via the path form: `POST /v1/api/ofac/records-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `list` | string | yes | Which OFAC list: `sdn` (Specially Designated Nationals, export files SDN_ENHANCED.XML / SDN.XML) or `consolidated` (the Consolidated non-SDN list: SSI, FSE, CAPTA, PLC, MBS, CMIC..., export files CONS_ENHANCED.XML /…  |
| `cursor` | string |  | The `next_cursor` of the previous page; omit for the first page.  |
| `page_size` | number |  | Maximum records per page (pages may be shorter).  |

## Details

This API returns a paginated list of current OFAC sanctions records for either the Specially Designated Nationals or Consolidated list. Requests require specifying the target list name and accept an optional cursor and page size. Each record includes entity classifications, aliases, addresses, sanctions programs, and legal measures.

### Use cases

- Ingesting the full active SDN or Consolidated sanctions dataset into an internal database for batch compliance screening.
- Extracting all structured aliases, addresses, and identifiers associated with designated entities.
- Seeding an initial local sanctions catalog before tracking ongoing updates.
- Auditing internal customer and vendor databases against current sanctions designations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/records-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"list": "sdn"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | The `next_cursor` of the previous page; omit for the first page. |
| `list` | string | Yes | Which OFAC list: `sdn` (Specially Designated Nationals, export files SDN_ENHANCED.XML / SDN.XML) or `consolidated` (the Consolidated non-SDN list: SSI, FSE, CAPTA, PLC, MBS, CMIC..., export files CONS_ENHANCED.XML / CONSOLIDATED.XML). |
| `page_size` | number | No | Maximum records per page (pages may be shorter). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data_as_of": "2026-12-10T00:00:00-05:00",
  "etag": "\"2f59661ec16d0841fe99849320ee65d4\"",
  "file_name": "SDN_ENHANCED.XML",
  "file_size": 111185990,
  "list": "sdn",
  "next_cursor": "v1|sdn|1120|\"2f59661ec16d0841fe99849320ee65d4\"|111185990|625917|2026-12-10T00:00:00-05:00",
  "next_offset": 625917,
  "observed_at_ms": 1797196991352,
  "publication_id": 1120,
  "records": [
    {
      "addresses": [
        {
          "address_id": 25,
          "city": "Havana",
          "country": "Cuba",
          "lines": [],
          "other_parts": [],
          "postal_code": null,
          "state_province": null
        }
      ],
      "birth_dates": [],
      "birth_places": [],
      "citizenships": [],
      "delisted": null,
      "entity_type": "organization",
      "entity_type_raw": "Entity",
      "extra": {
        "features": []
      },
      "identifiers": [],
      "identity_id": 4375,
      "legal_basis": [],
      "listed_on": "1986-12-10",
      "lists": [
        {
          "listed_on": "1986-12-10",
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
          "name": "AEROCARIBBEAN AIRLINES",
          "script": "Latin",
          "type": "primary"
        }
      ],
      "nationalities": [],
      "primary_name": "AEROCARIBBEAN AIRLINES",
      "programs": [
        "CUBA"
      ],
      "publication_id": 1120,
      "relationships": [],
      "remarks": null,
      "retrieved_at": "2026-12-13T21:23:10Z",
      "sanctions_types": [
        "Block"
      ],
      "source_id": 36,
      "source_record_id": "ofac:36",
      "source_url": "https://sanctionslistservice.ofac.treas.gov/entities/36",
      "un_reference": null
    }
  ],
  "retrieved_at": "2026-12-13T21:23:10Z",
  "source_url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN_ENHANCED.XML"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `list` | The sanctions list code returned, such as sdn or consolidated. |
| `publication_id` | Integer identifying the specific OFAC publication release represented by the data. |
| `next_cursor` | Pagination string to supply in the cursor parameter for the next page, or null when reading is complete. |
| `records[].source_record_id` | Canonical record identifier consisting of the source prefix and source ID (for example, ofac:36). |
| `records[].entity_type` | Normalized classification of the target, such as organization or individual. |
| `records[].primary_name` | Primary name of the sanctioned entity. |
| `records[].names[]` | List of primary names and alternate aliases, including script, alias type, and low-quality flags. |
| `records[].addresses[]` | List of physical addresses associated with the record, including street lines, city, postal code, and country. |
| `records[].programs[]` | Array of OFAC sanctions programs associated with the designation (for example, CUBA). |
| `records[].measures[]` | Array of applied sanctions measures, such as asset_freeze. |

### Notes

- Pagination requires passing next_cursor into the cursor parameter of the next request; pages may return fewer items than page_size but will not be empty before the end.
- Cursors are tied to a single publication version; if OFAC publishes a new file during pagination, the API returns an invalid_input error with issue code publication_changed and pagination must restart from the beginning.
- Check [ofac/source-status](/apis/ofac/source-status) first to confirm whether the publication has changed before running a full sync, or use [ofac/records-changes](/apis/ofac/records-changes) to retrieve incremental updates.
- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/records-list.json`](../../../catalog/models/ofac/records-list.json) · Store page: https://www.sandbase.ai/model/ofac/records-list
