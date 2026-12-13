# PyPI Release API: pricing, parameters and code examples

`pypi/release` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Check a specific version: dependency pins, Python compatibility, wheels/sdist available with hashes, whether it was yanked, and advisories for that exact version.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/release", "project": "-", "version": "2.32.3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/release', {'project': '-', 'version': '2.32.3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/release", {
  "project": "-",
  "version": "2.32.3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/release", sandbase.Params{
	"project": "-",
	"version": "2.32.3",
})
```

Same call via the path form: `POST /v1/api/pypi/release` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `project` | string | yes | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$.  |
| `version` | string | yes | Release version exactly as listed by PyPI (PEP 440 string, e.g. `2.32.3`). Pattern: ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$.  |
| `include_description` | boolean |  | Also return the long description.  |

## Details

This API retrieves metadata, distribution files, file hashes, and vulnerability advisories for an exact PyPI release. It requires a package name and a PEP 440 release version string, with an optional parameter to include the long description.

### Use cases

- Verify dependency specifications and supported Python versions for a target release.
- Retrieve file sizes, upload timestamps, and checksums to validate downloaded wheel or source archives.
- Check whether a specific release has been yanked or has associated security vulnerability advisories.
- Inspect package license metadata and Trove classifiers prior to integrating a dependency.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/release" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"project": "-", "version": "2.32.3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_description` | boolean | No | Also return the long description. |
| `project` | string | Yes | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$. |
| `version` | string | Yes | Release version exactly as listed by PyPI (PEP 440 string, e.g. `2.32.3`). Pattern: ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3e76e5439d49d3e2d37d43fcd1c5915b6d781ff1a5f5315c889042d50ca69268",
      "capability": "packages/release",
      "error": {
        "code": "invalid_option",
        "message": "pypi-org/release: data/project must match pattern \"^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$\".",
        "status": 400
      },
      "feedbackRef": "aFDSJ5IYKY9",
      "feedbackToken": "v1.WyIzZTc2ZTU0MzlkNDlkM2UyZDM3ZDQzZmNkMWM1OTE1YjZkNzgxZmYxYTVmNTMxNWM4ODkwNDJkNTBjYTY5MjY4IiwicHlwaS1vcmciLCJwYWNrYWdlcy9yZWxlYXNlIiwxNzk3MTY4MTg3XQ.nQiyJSK...",
      "provider": "pypi-org"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the operation execution records and result payloads. |
| `alexandria[].alexandriaId` | Unique hex-encoded identifier for the execution record. |
| `alexandria[].capability` | Identifier of the executed capability, indicating the package release operation. |
| `alexandria[].error.code` | Machine-readable error classification string returned when a query fails validation. |
| `alexandria[].error.message` | Detailed text explanation of the error, including violated pattern rules. |
| `alexandria[].error.status` | Standard HTTP numeric status code corresponding to the error outcome. |
| `alexandria[].feedbackRef` | Reference identifier used to log feedback or trace the specific execution. |
| `alexandria[].provider` | Identifier of the data provider fulfilling the release request. |

### Notes

- The project name must match the pattern ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$ and undergoes standard PEP 503 normalization where case is ignored and periods, underscores, and hyphens are treated as equivalent.
- The version string must follow PEP 440 format and conform to the pattern ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$.
- To view general project-level information across all releases, use [pypi/project](/apis/pypi/project), or use [pypi/files](/apis/pypi/files) to inspect archive downloads.
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/release.json`](../../../catalog/models/pypi/release.json) · Store page: https://www.sandbase.ai/model/pypi/release
