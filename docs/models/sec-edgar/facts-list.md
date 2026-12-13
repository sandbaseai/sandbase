# SEC EDGAR Facts List API: pricing, parameters and code examples

`sec-edgar/facts-list` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Bulk collection of a filer's financial facts.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/facts-list", "cik": "320193"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/facts-list', {'cik': '320193'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/facts-list", {
  "cik": "320193"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/facts-list", sandbase.Params{
	"cik": "320193",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/facts-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string | yes | SEC Central Index Key, with or without leading zeros.  |
| `taxonomy` | string |  | Only this taxonomy (us-gaap, dei, ifrs-full, srt). Default: all. Pattern: ^[a-z][a-z0-9-]{1,30}$.  |
| `page_size` | number |  | Facts per page (default 2000).  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

Every XBRL fact of one filer from companyfacts, paged by fact in a deterministic order (taxonomy, tag, unit, then array index): concept, unit, value, start, end, accn, form, filed, fy, fp, frame and is_frame_fact. Restatements are not resolved (the same period and unit can carry several values); fy and fp describe the filing, not the period. Each page re-downloads the document and pins its SHA-256.

### When to use

Bulk collection of a filer's financial facts. Use concept for one tag.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/facts-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | Yes | SEC Central Index Key, with or without leading zeros. |
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `page_size` | number | No | Facts per page (default 2000). |
| `taxonomy` | string | No | Only this taxonomy (us-gaap, dei, ifrs-full, srt). Default: all. Pattern: ^[a-z][a-z0-9-]{1,30}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cik": "0000320193",
  "count": 2000,
  "entity_name": "Apple Inc.",
  "has_more": true,
  "next_offset": 2000,
  "observed_at_ms": 1797128952204,
  "offset": 0,
  "publication_id": "f085735b4d08fb116ade18d24247ffabe11df8eb52eae6556b165831f15ef1ad",
  "records": [
    {
      "accn": "0001193125-09-153165",
      "concept": "dei:EntityCommonStockSharesOutstanding",
      "end": "2009-06-27",
      "filed": "2009-07-22",
      "form": "10-Q",
      "fp": "Q3",
      "frame": "CY2009Q2I",
      "fy": 2009,
      "is_frame_fact": true,
      "label": "Entity Common Stock, Shares Outstanding",
      "publication_id": "f085735b4d08fb116ade18d24247ffabe11df8eb52eae6556b165831f15ef1ad",
      "retrieved_at": "2026-12-13T02:29:12Z",
      "source_record_id": "0000320193:dei:EntityCommonStockSharesOutstanding:shares:0001193125-09-153165:-:2009-06-27:0",
      "source_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json",
      "start": null,
      "tag": "EntityCommonStockSharesOutstanding",
      "taxonomy": "dei",
      "unit": "shares",
      "value": 895816758
    }
  ],
  "source_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json",
  "taxonomy": null,
  "total_records": 25604
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/facts-list.json`](../../../catalog/models/sec-edgar/facts-list.json) · Store page: https://www.sandbase.ai/model/sec-edgar/facts-list
