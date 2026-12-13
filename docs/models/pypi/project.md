# PyPI Project API: pricing, parameters and code examples

`pypi/project` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up a Python package by name or pasted pypi.org URL: what it is, who posts it, which Python versions and dependencies it needs, which versions exist, and whether the current release has advisories.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/project"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/project', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/project", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/project", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pypi/project` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted https://pypi.org/project/{name}/ (or /pypi/{name}/json) URL; alternative to `project`.  |
| `project` | string |  | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$.  |
| `include_description` | boolean |  | Also return the long description (README, often tens of KB).  |

## Details

The PyPI Project API returns metadata for a Python package, including latest release details, dependency markers, Python version requirements, release history, and vulnerability advisories. It requires either a package name in `project` or a PyPI package URL in `url`. You can optionally fetch the full README description by enabling `include_description`.

### Use cases

- Verify supported Python versions and dependency specifications before installing a package.
- Check whether the latest release of a package has known security advisories or yanked files.
- Inspect the full release history and file counts to audit package maintenance activity.
- Retrieve package checksums and file sizes for the current release to validate distribution integrity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/project" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_description` | boolean | No | Also return the long description (README, often tens of KB). |
| `project` | string | No | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$. |
| `url` | string | No | A pasted https://pypi.org/project/{name}/ (or /pypi/{name}/json) URL; alternative to `project`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7f1dbe5b8c3730dafea5fe3e5820f8274a89247ab04cc5f7d223563c2e4377a3",
      "capability": "packages/project",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide exactly one of `project` or `url`",
        "status": 400
      },
      "feedbackRef": "a36AhWvbI4N",
      "feedbackToken": "v1.WyI3ZjFkYmU1YjhjMzczMGRhZmVhNWZlM2U1ODIwZjgyNzRhODkyNDdhYjA0Y2M1ZjdkMjIzNTYzYzJlNDM3N2EzIiwicHlwaS1vcmciLCJwYWNrYWdlcy9wcm9qZWN0IiwxNzk3MTY4MTg2XQ._NJAVkB...",
      "provider": "pypi-org",
      "providerRequestId": "1a589695-d20d-4704-ab74-9e9dde1ac5a7",
      "workflowRunId": "1a589695-d20d-4704-ab74-9e9dde1ac5a7"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing execution results or error details for the requested package operation. |
| `alexandria[].alexandriaId` | Unique internal identifier for the platform operation execution. |
| `alexandria[].capability` | The capability name of the executed operation, such as 'packages/project'. |
| `alexandria[].error.code` | Machine-readable error code indicating why the request failed, such as 'invalid_option'. |
| `alexandria[].error.message` | Detailed message describing why the input options were rejected. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 400. |
| `alexandria[].provider` | The data provider identifier handling the request, such as 'pypi-org'. |
| `alexandria[].workflowRunId` | UUID identifying the specific execution workflow instance. |

### Notes

- Requests must provide exactly one target parameter: either `project` or `url`.
- Package names in `project` follow PEP 503 normalization rules, treating hyphens, underscores, dots, and letter cases as equivalent.
- Set `include_description` to true to include the complete README text, which may significantly increase the response size.
- For details on a specific version rather than the latest release, refer to [pypi/release](/apis/pypi/release) or [pypi/files](/apis/pypi/files).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/project.json`](../../../catalog/models/pypi/project.json) · Store page: https://www.sandbase.ai/model/pypi/project
