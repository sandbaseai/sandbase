# OFAC Sanctions Records List API: pricing, parameters and code examples

`ofac/records-list` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Collect the whole SDN or Consolidated list record by record.

## Pricing

- **$0.01 per call** (USD)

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

The full current list, one page of records at a time, read from the official Enhanced XML export (GET /api/PublicationPreview/exports/SDN_ENHANCED.XML or CONS_ENHANCED.XML, 302 to the presigned S3 object) with HTTP Range windows so every fetch stays under the 32 MiB cap: a page fetches one byte window (page_size x 16 KiB, 256 KiB to 8 MiB, grown up to 24 MiB when a single entity is larger), shapes the complete <entity> elements in it (at most page_size; a page may be shorter than page_size, never empty before the end) and returns a cursor holding the byte offset after the last record. The cursor is pinned to the S3 object (x-amz-meta-publication-id, ETag, byte size): when OFAC posts a new file between pages the next call fails with invalid_input, issue code `publication_changed` at /cursor, instead of mixing publications; start again without a cursor. The Consolidated list (481 records, 3.8 MB) takes five pages of 100; the SDN list (about 19,500 records, 110 MB) about 200. Records are in file order and carry source_record_id, source_url, publication_id and retrieved_at.

### When to use

Collect the whole SDN or Consolidated list record by record. Use `source_status` first to learn the publication and skip unchanged lists; use `records_changes` for deltas.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data_as_of": "2026-09-14T00:00:00",
  "etag": "\"c3c6cc83b5526fc19c9b638ea999313f\"",
  "file_name": "CONS_ENHANCED.XML",
  "file_size": 3829359,
  "list": "consolidated",
  "next_cursor": "v1|consolidated|1054|\"c3c6cc83b5526fc19c9b638ea999313f\"|3829359|147440|2026-09-14T00:00:00",
  "next_offset": 147440,
  "observed_at_ms": 1792279367689,
  "publication_id": 1054,
  "records": [
    {
      "addresses": [
        {
          "address_id": 12813,
          "city": null,
          "country": null,
          "lines": [],
          "other_parts": [],
          "postal_code": null,
          "state_province": null
        }
      ],
      "birth_dates": [
        {
          "approximate": false,
          "from": "1951-01-01",
          "is_range": false,
          "to": "1951-12-31",
          "value": "1951"
        }
      ],
      "birth_places": [
        "Umm Tuba"
      ],
      "citizenships": [],
      "delisted": null,
      "entity_type": "person",
      "entity_type_raw": "Individual",
      "extra": {
        "features": []
      },
      "identifiers": [],
      "identity_id": 1979,
      "legal_basis": [
        "General License 4 Under EO 13224 (Terrorism)"
      ],
      "listed_on": "2006-04-12",
      "lists": [
        {
          "listed_on": "2006-04-12",
          "name": "Non-SDN Palestinian Legislative Council List"
        }
      ],
      "measures": [
        "other"
      ],
      "names": [
        {
          "alias_type": null,
          "is_low_quality": false,
          "name": "ABU TEIR, Mohammed",
          "script": "Latin",
          "type": "primary"
        }
      ],
      "nationalities": [],
      "primary_name": "ABU TEIR, Mohammed",
      "programs": [
        "NS-PLC"
      ],
      "publication_id": 1054,
      "relationships": [],
      "remarks": null,
      "retrieved_at": "2026-10-17T23:22:43Z",
      "sanctions_types": [
        "Reject"
      ],
      "source_id": 9640,
      "source_record_id": "ofac:9640",
      "source_url": "https://sanctionslistservice.ofac.treas.gov/entities/9640",
      "un_reference": null
    }
  ],
  "retrieved_at": "2026-10-17T23:22:43Z",
  "source_url": "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/CONS_ENHANCED.XML"
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/records-list.json`](../../../catalog/models/ofac/records-list.json) · Store page: https://www.sandbase.ai/model/ofac/records-list
