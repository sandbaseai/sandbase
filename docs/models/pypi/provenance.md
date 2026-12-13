# PyPI Provenance API: pricing, parameters and code examples

`pypi/provenance` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting it.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/provenance", "filename": "files[].filename", "project": "-", "version": "2.32.3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/provenance', {'filename': 'files[].filename', 'project': '-', 'version': '2.32.3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/provenance", {
  "filename": "files[].filename",
  "project": "-",
  "version": "2.32.3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/provenance", sandbase.Params{
	"filename": "files[].filename",
	"project": "-",
	"version": "2.32.3",
})
```

Same call via the path form: `POST /v1/api/pypi/provenance` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `project` | string | yes | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$.  |
| `version` | string | yes | Release version exactly as listed by PyPI (PEP 440 string, e.g. `2.32.3`). Pattern: ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$.  |
| `filename` | string | yes | Distribution filename from `files[].filename` (e.g. `requests-2.34.2.tar.gz`). Pattern: ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$.  |

## Details

This API retrieves PEP 740 cryptographic provenance and attestation records for a single distribution file on PyPI. It requires the package name, release version, and exact archive filename. The output details Trusted Publisher identities—such as source repository, workflow, and build environment—as well as in-toto attestation subjects and predicate types.

### Use cases

- Verify that a downloaded wheel was built by an authorized GitHub Actions workflow before running it in a CI/CD pipeline.
- Inspect supply chain integrity data for a source distribution to ensure it has not been tampered with post-build.
- Check whether a third-party Python dependency uses PyPI Trusted Publishing or traditional API tokens.
- Validate in-toto cryptographic subject hashes against locally downloaded archive artifacts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/provenance" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"filename": "files[].filename", "project": "-", "version": "2.32.3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `filename` | string | Yes | Distribution filename from `files[].filename` (e.g. `requests-2.34.2.tar.gz`). Pattern: ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$. |
| `project` | string | Yes | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$. |
| `version` | string | Yes | Release version exactly as listed by PyPI (PEP 440 string, e.g. `2.32.3`). Pattern: ^[A-Za-z0-9][A-Za-z0-9._+!~-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d681c46e4d5c616dad549bb73ad698e64702618fb53d97a911575ecd878e1dfe",
      "capability": "packages/provenance",
      "error": {
        "code": "invalid_option",
        "message": "pypi-org/provenance: data/filename must match pattern \"^[A-Za-z0-9][A-Za-z0-9._+!~-]*$\", data/project must match pattern \"^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z...",
        "status": 400
      },
      "feedbackRef": "aeB7wx9Yro2",
      "feedbackToken": "v1.WyJkNjgxYzQ2ZTRkNWM2MTZkYWQ1NDliYjczYWQ2OThlNjQ3MDI2MThmYjUzZDk3YTkxMTU3NWVjZDg3OGUxZGZlIiwicHlwaS1vcmciLCJwYWNrYWdlcy9wcm92ZW5hbmNlIiwxNzk3MTY4MTg2XQ.6Ew...",
      "provider": "pypi-org"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique tracking identifier assigned to the provenance lookup execution. |
| `alexandria[].capability` | Identifier of the executed operation, set to packages/provenance. |
| `alexandria[].provider` | Upstream service provider responding to the query, typically pypi-org. |
| `alexandria[].error.code` | Machine-readable error category string returned if the request fails validation. |
| `alexandria[].error.message` | Description of the validation failure or reason the provenance record could not be fetched. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Reference identifier for tracking, debugging, or submitting feedback about the query. |

### Notes

- You can discover valid filenames for a given package and version by querying [pypi/files](/apis/pypi/files) or [pypi/release](/apis/pypi/release).
- The project parameter supports PEP 503 normalization: hyphens, underscores, and periods are treated as interchangeable, and casing is ignored.
- If a distribution archive was published without PEP 740 attestations, the endpoint returns with has_provenance set to false.
- The project, version, and filename parameters are strictly validated against regex patterns requiring leading alphanumeric characters.
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/provenance.json`](../../../catalog/models/pypi/provenance.json) · Store page: https://www.sandbase.ai/model/pypi/provenance
