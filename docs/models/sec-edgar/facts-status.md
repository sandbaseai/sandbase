# SEC EDGAR Facts Status API: pricing, parameters and code examples

`sec-edgar/facts-status` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before paging facts_list for a CIK, or to detect that a filer's facts changed.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/facts-status", "cik": "320193"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/facts-status', {'cik': '320193'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/facts-status", {
  "cik": "320193"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/facts-status", sandbase.Params{
	"cik": "320193",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/facts-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string | yes | SEC Central Index Key, with or without leading zeros.  |

## Details

Version check of one filer's XBRL companyfacts document (data.sec.gov sends no ETag or Last-Modified, so the SHA-256 of the body is the publication_id): size, fact, concept and frame-fact counts, per-taxonomy and per-unit counts, earliest and latest filing dates.

### When to use

Before paging facts_list for a CIK, or to detect that a filer's facts changed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/facts-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | Yes | SEC Central Index Key, with or without leading zeros. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cik": "0000320193",
  "concept_count": 520,
  "content_hash": "f085735b4d08fb116ade18d24247ffabe11df8eb52eae6556b165831f15ef1ad",
  "earliest_filed": "2009-07-22",
  "entity_name": "Apple Inc.",
  "file_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json",
  "frame_fact_count": 10025,
  "hash_source": "sha256_of_body",
  "latest_filed": "2026-11-06",
  "observed_at_ms": 1797128952557,
  "publication_id": "f085735b4d08fb116ade18d24247ffabe11df8eb52eae6556b165831f15ef1ad",
  "published_at": null,
  "record_count": 25604,
  "size_bytes": 3859564,
  "source_url": "https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json",
  "taxonomies": [
    {
      "concept_count": 2,
      "fact_count": 91,
      "taxonomy": "dei"
    }
  ],
  "units": [
    {
      "fact_count": 6,
      "unit": "Store"
    }
  ]
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/facts-status.json`](../../../catalog/models/sec-edgar/facts-status.json) · Store page: https://www.sandbase.ai/model/sec-edgar/facts-status
