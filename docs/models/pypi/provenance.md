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

PEP 740 provenance for one distribution file from the integrity API (`/integrity/{project}/{version}/{filename}/provenance`): Trusted Publisher identity (kind, repository, workflow, environment) and each attestation's in-toto subjects and predicate type. A file without attestations returns `has_provenance: false`.

### When to use

Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting it.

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

### Notes

- Data comes from PyPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/provenance.json`](../../../catalog/models/pypi/provenance.json) · Store page: https://www.sandbase.ai/model/pypi/provenance
