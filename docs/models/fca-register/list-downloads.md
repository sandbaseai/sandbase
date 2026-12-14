# FCA Register List Downloads API: pricing, parameters and code examples

`fca-register/list-downloads` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You want a whole register extract (investment firms, PSD/EMD agents, appointed representatives ...) rather than per-record calls.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/list-downloads"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/list-downloads', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/list-downloads", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/list-downloads", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fca-register/list-downloads` with the body above minus `model`.

## Details

Returns a directory of official bulk extract files available from the FCA Register, including file titles, direct download URLs, and last-modified timestamps. The endpoint requires no input parameters.

### Use cases

- Mirroring entire FCA register datasets into an internal database for offline analysis.
- Automating daily ingestion of full firm permission and agent data instead of querying individual records.
- Checking file modification timestamps to trigger downstream extract-transform-load (ETL) pipelines only when files update.
- Retrieving the download link for the official data dictionary and readme documentation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/list-downloads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 17,
  "downloads": [
    {
      "last_modified": "2017-10-20T13:50:39.000Z",
      "name": "Readme",
      "order": 0,
      "title": "Downloads Description (DOC)",
      "url": "https://register.fca.org.uk/servlet/servlet.FileDownload?file=015b0000006CXKz"
    }
  ],
  "observed_at_ms": 1797196983919
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of available download items returned in the response. |
| `downloads[]` | List of available bulk download files and their metadata. |
| `downloads[].last_modified` | ISO 8601 timestamp in UTC indicating when the file was last updated by the register. |
| `downloads[].name` | Short code or identifier for the download dataset. |
| `downloads[].order` | Integer indicating the display sort order of the file. |
| `downloads[].title` | Human-readable label describing the contents and format of the file. |
| `downloads[].url` | Direct HTTPS link to download the file. |
| `observed_at_ms` | Epoch timestamp in milliseconds recording when this directory listing was fetched. |

### Notes

- This endpoint accepts an empty request body `{}` and does not use pagination.
- The returned download URLs point directly to raw files, primarily CSV exports and DOC format documentation.
- If you need targeted queries for individual entities rather than bulk data dumps, use [fca-register/search-firms](/apis/fca-register/search-firms) or [fca-register/get-firm](/apis/fca-register/get-firm).
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/list-downloads.json`](../../../catalog/models/fca-register/list-downloads.json) · Store page: https://www.sandbase.ai/model/fca-register/list-downloads
