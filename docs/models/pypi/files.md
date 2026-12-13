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

Every distribution file of a project from the Simple repository API (PEP 691 JSON, `/simple/{project}/`): filename, download URL, sha256, size, upload time, `requires_python`, yanked state and provenance URL, plus the full version list and project status. The index has no server pages; `cursor`/`limit` window the file list.

### When to use

Enumerate all files across all versions of a package (for mirroring, hash pinning or compatibility scans), or get the complete version list cheaply.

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

### Notes

- Data comes from PyPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/files.json`](../../../catalog/models/pypi/files.json) · Store page: https://www.sandbase.ai/model/pypi/files
