# US Census Saipe Status API: pricing, parameters and code examples

`census/saipe-status` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before a collection run, to learn the current SAIPE year and whether the files changed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API returns version and file metadata for the latest Small Area Income and Poverty Estimates (SAIPE) state-and-county data release. It provides download URLs, layout documentation links, directory listings, and change-detection timestamps. The endpoint requires an empty JSON object as input.

### Use cases

- Checking if a new annual SAIPE dataset has been published before launching automated data pipelines.
- Tracking file changes and re-releases using the publication identifier and modified timestamps.
- Retrieving direct URLs to individual state and national text estimate files.
- Auditing the full list of historical survey years available in the public archive.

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

### Response fields

| Field | Meaning |
|---|---|
| `year` | The latest four-digit release year detected for the state-and-county estimates. |
| `directory_url` | Full URL to the folder containing data files for the latest release year. |
| `layout_url` | Full URL to the technical documentation text file describing the column layout. |
| `publication_id` | Identifier combining the program year, primary file name, and ISO 8601 modification timestamp. |
| `published_at` | ISO 8601 UTC timestamp indicating when the main national dataset file was last modified. |
| `files[].file_name` | Name of the file located in the release directory. |
| `files[].kind` | Category of the file, such as state-level breakdown. |
| `files[].url` | Direct HTTP download link for the specific file. |
| `years_available[]` | Four-digit integer representing an available survey year in the archive. |

### Notes

- The request body does not accept filtering parameters and must be submitted as an empty JSON object.
- File metrics like line counts and SHA-256 hashes are calculated for primary national files; state-level files may leave content_hash, record_count, and size_bytes as null.
- To query individual estimate rows rather than tracking raw file releases, use [census/saipe-get](/apis/census/saipe-get) or [census/saipe-list](/apis/census/saipe-list).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/saipe-status.json`](../../../catalog/models/census/saipe-status.json) · Store page: https://www.sandbase.ai/model/census/saipe-status
