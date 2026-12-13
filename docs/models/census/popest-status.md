# US Census Popest Status API: pricing, parameters and code examples

`census/popest-status` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before a collection run, to learn the current vintage and whether a PEP file changed since the last run.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/popest-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/popest-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/popest-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/popest-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/census/popest-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `state` | string |  | Optional 2-digit state FIPS: also HEAD that state's sub-est<YYYY>_<state>.csv and report it under files. Pattern: ^[0-9]{2}$.  |

## Details

Cheap version check of the Population Estimates Program (PEP) file tree on www2.census.gov: newest 2020-YYYY vintage directory, then HEAD of counties/totals/co-est<YYYY>-alldata.csv and cities/totals/sub-est<YYYY>.csv (size, Last-Modified, publication_id = v<YYYY>:<file>:<Last-Modified>), plus the per-state sub-county files from the cities/totals listing. No publisher hash exists; popest_list reports the SHA-256 of the file it reads.

### When to use

Before a collection run, to learn the current vintage and whether a PEP file changed since the last run.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/popest-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `state` | string | No | Optional 2-digit state FIPS: also HEAD that state's sub-est<YYYY>_<state>.csv and report it under files. Pattern: ^[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "files": [
    {
      "content_hash": null,
      "file": "counties",
      "file_name": "co-est2025-alldata.csv",
      "last_modified": "2026-03-26T12:15:28Z",
      "publication_id": "v2025:co-est2025-alldata.csv:2026-03-26T12:15:28Z",
      "published_at": "2026-03-26T12:15:28Z",
      "size_bytes": 2071735,
      "state": null,
      "url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv"
    }
  ],
  "observed_at_ms": 1792345676966,
  "retrieved_at": "2026-10-18T17:47:56Z",
  "source_url": "https://www2.census.gov/programs-surveys/popest/datasets/",
  "subcounty_state_files": [
    {
      "file_name": "sub-est2025_1.csv",
      "listing_modified": "2026-05-14 08:45",
      "listing_size": "98K",
      "state": "01",
      "url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/cities/totals/sub-est2025_1.csv"
    }
  ],
  "vintage": 2025,
  "vintage_directory": "2020-2025",
  "vintage_url": "https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/",
  "vintages_available": [
    "2020-2021"
  ]
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/popest-status.json`](../../../catalog/models/census/popest-status.json) · Store page: https://www.sandbase.ai/model/census/popest-status
