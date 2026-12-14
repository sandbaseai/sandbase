# PyPI Files API: pricing, parameters and code examples

`pypi/files` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the complete version list cheaply.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/files", "project": "requests"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/files', {'project': 'requests'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/files", {
  "project": "requests"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/files", sandbase.Params{
	"project": "requests",
})
```

Same call via the path form: `POST /v1/api/pypi/files` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Files per page.  |
| `cursor` | string |  | `next_cursor` from the previous page; omit for the first page.  |
| `project` | string | yes | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$.  |

## Details

This API returns the full list of distribution files, version numbers, and repository status for a specified PyPI project. It requires a `project` name and accepts optional `cursor` and `limit` parameters to paginate through the files. Each file entry includes direct download links, SHA256 hashes, file sizes, Python version requirements, and yanked status flags.

### Use cases

- Verify local package caches against official SHA256 hashes to prevent supply chain tampering.
- Enumerate all downloadable wheel and source distributions to populate an internal package mirror.
- Inspect `requires_python` specifications across historical distributions to analyze Python version support.
- Check all project distributions to detect yanked files and retrieve withdrawal reasons.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/files" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"project": "requests"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | `next_cursor` from the previous page; omit for the first page. |
| `limit` | number | No | Files per page. |
| `project` | string | Yes | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_version": "1.4",
  "file_count": 244,
  "files": [
    {
      "filename": "requests-0.2.0.tar.gz",
      "provenance_url": null,
      "requires_python": null,
      "sha256": "813202ace4d9301a3c00740c700e012fb9f3f8c73ddcfe02ab558a8df6f175fd",
      "size": 5533,
      "upload_time": "2011-02-14T08:49:42.641660Z",
      "url": "https://files.pythonhosted.org/packages/ba/bb/dfa0141a32d773c47e4dede1a617c59a23b74dd302e449cf85413fc96bc4/requests-0.2.0.tar.gz",
      "yanked": false,
      "yanked_reason": null
    }
  ],
  "last_serial": 37059094,
  "name": "requests",
  "next_cursor": "100",
  "normalized_name": "requests",
  "observed_at_ms": 1797262522716,
  "offset": 0,
  "project_status": "active",
  "source_url": "https://pypi.org/simple/requests/",
  "version_count": 160,
  "versions": [
    "0.2.0"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `files[].filename` | The distribution filename, such as a source archive (.tar.gz) or wheel (.whl). |
| `files[].url` | The absolute HTTPS download URL for the package distribution file. |
| `files[].sha256` | The 64-character hexadecimal SHA256 hash digest of the distribution file. |
| `files[].size` | The file size in bytes. |
| `files[].upload_time` | The ISO 8601 UTC timestamp recording when the distribution file was uploaded to PyPI. |
| `files[].requires_python` | The Python version specifier string required by this distribution, or null if not defined. |
| `files[].yanked` | Boolean indicating whether the file has been yanked from the PyPI index. |
| `version_count` | The total number of unique release versions published for the project. |
| `versions[]` | An array containing every published version string for the project. |
| `next_cursor` | Opaque pagination cursor string to pass into `cursor` on the next request to fetch the next batch of files. |

### Notes

- Project names are automatically normalized under PEP 503 rules, meaning names are case-insensitive and hyphens, underscores, and periods are treated as identical.
- File arrays are paginated using `cursor` and `limit`, while `versions` always contains the complete version history regardless of pagination offset.
- For granular per-release metadata such as project descriptions, dependencies, and author profiles, use [pypi/release](/apis/pypi/release) or [pypi/project](/apis/pypi/project).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/files.json`](../../../catalog/models/pypi/files.json) · Store page: https://www.sandbase.ai/model/pypi/files
