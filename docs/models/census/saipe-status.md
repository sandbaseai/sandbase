# US Census Saipe Status API: pricing, parameters and code examples

`census/saipe-status` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before a collection run, to learn the current SAIPE year and whether the files changed.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/saipe-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/saipe-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/saipe-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/saipe-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/census/saipe-status` with the body above minus `model`.

## Details

Cheap version check of the Small Area Income and Poverty Estimates (SAIPE) state-and-county files on www2.census.gov: newest year directory, the file listing (est<yy>all.txt, est<yy>us.txt, est<yy>-<st>.txt and the .xls twins), and for the national files est<yy>all.txt and est<yy>us.txt the exact size, Last-Modified, SHA-256 and line count (they are fetched: the server sends them gzip-encoded without Content-Length). publication_id = saipe<year>:<file>:<Last-Modified>.

### When to use

Before a collection run, to learn the current SAIPE year and whether the files changed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/saipe-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "directory_url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/",
  "files": [
    {
      "content_hash": null,
      "file_name": "est25-ak.txt",
      "kind": "state",
      "last_modified": null,
      "listing_modified": "2026-12-10 08:16",
      "listing_size": "8.0K",
      "publication_id": null,
      "record_count": null,
      "size_bytes": null,
      "state": "AK",
      "url": "https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25-ak.txt"
    }
  ],
  "layout_url": "https://www2.census.gov/programs-surveys/saipe/technical-documentation/file-layouts/state-county/2025-estimate-layout.txt",
  "observed_at_ms": 1797167748927,
  "publication_id": "saipe2025:est25all.txt:2026-12-10T15:17:19Z",
  "published_at": "2026-12-10T15:17:19Z",
  "retrieved_at": "2026-12-13T13:15:48Z",
  "source_url": "https://www2.census.gov/programs-surveys/saipe/datasets/",
  "year": 2025,
  "years_available": [
    1989
  ]
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/saipe-status.json`](../../../catalog/models/census/saipe-status.json) · Store page: https://www.sandbase.ai/model/census/saipe-status
