# PyPI Files API: pricing, parameters and code examples

`pypi/files` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the complete version list cheaply.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/files", "project": "-"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/files', {'project': '-'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/files", {
  "project": "-"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/files", sandbase.Params{
	"project": "-",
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

The PyPI Files API returns distribution file records and metadata for every release of a given PyPI package, including download URLs, hashes, file sizes, and Python version constraints. It requires a valid `project` name conforming to PEP 503 normalization rules, along with optional pagination parameters. Use this endpoint to inspect distribution assets and version histories without querying individual release pages.

### Use cases

- Pin exact sha256 hashes and download URLs for lockfiles across multiple package versions.
- Mirror PyPI wheel and source distribution files locally for offline builds or private repositories.
- Evaluate Python compatibility constraints (`requires_python`) across an entire project's release history.
- Detect yanked releases and locate cryptographic provenance attestations for security auditing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/files" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"project": "-"}'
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
  "alexandria": [
    {
      "alexandriaId": "3a1626dee97a24f65cb21caf586017d4999726a05d66ebf88e1b93d97c7cf0cb",
      "capability": "packages/files",
      "error": {
        "code": "invalid_option",
        "message": "pypi-org/files: data/project must match pattern \"^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$\".",
        "status": 400
      },
      "feedbackRef": "a7CN-GtwgJh",
      "feedbackToken": "v1.WyIzYTE2MjZkZWU5N2EyNGY2NWNiMjFjYWY1ODYwMTdkNDk5OTcyNmEwNWQ2NmViZjg4ZTFiOTNkOTdjN2NmMGNiIiwicHlwaS1vcmciLCJwYWNrYWdlcy9maWxlcyIsMTc5NzE2ODE4Nl0.N-mgs3NQhD...",
      "provider": "pypi-org"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing response items or error details returned for the requested operation. |
| `alexandria[].alexandriaId` | A unique hex identifier assigned to the internal processing execution of this request. |
| `alexandria[].capability` | The specific capability or operation that handled the request, such as `packages/files`. |
| `alexandria[].error.code` | A machine-readable error code string indicating why the request failed, such as `invalid_option`. |
| `alexandria[].error.message` | A descriptive error message detailing validation failures or schema mismatch issues. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 400. |
| `alexandria[].feedbackRef` | A short reference identifier useful for reporting or tracing this specific request. |
| `alexandria[].provider` | The identifier of the upstream service handling the request, such as `pypi-org`. |

### Notes

- The `project` parameter must match the regex `^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$`; invalid inputs result in a 400 error status.
- Pagination is handled via `limit` (number of files per page) and `cursor` (pass the `next_cursor` from the previous page).
- To retrieve release-level metadata or project-level summaries instead of raw distribution files, see [pypi/release](/apis/pypi/release) or [pypi/project](/apis/pypi/project).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/files.json`](../../../catalog/models/pypi/files.json) · Store page: https://www.sandbase.ai/model/pypi/files
