# PyPI Provenance API: pricing, parameters and code examples

`pypi/provenance` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Verify where a specific wheel or sdist was built and published from (GitHub/GitLab Trusted Publishing) before trusting it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/provenance", "filename": "requests-2.34.2.tar.gz", "project": "requests", "version": "2.34.2"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/provenance', {'filename': 'requests-2.34.2.tar.gz', 'project': 'requests', 'version': '2.34.2'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/provenance", {
  "filename": "requests-2.34.2.tar.gz",
  "project": "requests",
  "version": "2.34.2"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/provenance", sandbase.Params{
	"filename": "requests-2.34.2.tar.gz",
	"project": "requests",
	"version": "2.34.2",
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

This API retrieves PEP 740 provenance metadata and cryptographic attestations for a specific PyPI distribution file. It requires the PyPI project name, release version, and exact file name. The response reports whether provenance exists along with details about the Trusted Publisher identity and in-toto attestation statements.

### Use cases

- Verify that a wheel or source distribution originated from an expected source code repository and workflow before installation.
- Validate the SHA-256 checksums contained in signing attestations against local package artifacts.
- Audit Python dependencies across an organization to detect packages published without PEP 740 provenance.
- Inspect the exact CI/CD deployment environment and workflow file used to publish a package version.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/provenance" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"filename": "requests-2.34.2.tar.gz", "project": "requests", "version": "2.34.2"}'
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
  "api_version": 1,
  "bundle_count": 1,
  "bundles": [
    {
      "attestation_count": 1,
      "attestations": [
        {
          "has_certificate": true,
          "predicate_type": "https://docs.pypi.org/attestations/publish/v1",
          "statement_type": "https://in-toto.io/Statement/v1",
          "subjects": [
            {
              "name": "requests-2.34.2.tar.gz",
              "sha256": "f288924cae4e29463698d6d60bc6a4da69c89185ad1e0bcc4104f584e960b9ed"
            }
          ],
          "transparency_entry_count": 1,
          "version": 1
        }
      ],
      "publisher": {
        "environment": "publish",
        "kind": "GitHub",
        "repository": "psf/requests",
        "workflow": "publish.yml"
      }
    }
  ],
  "filename": "requests-2.34.2.tar.gz",
  "has_provenance": true,
  "observed_at_ms": 1797262530087,
  "project": "requests",
  "source_url": "https://pypi.org/integrity/requests/2.34.2/requests-2.34.2.tar.gz/provenance",
  "version": "2.34.2"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_provenance` | Boolean flag indicating whether PEP 740 provenance attestations exist for the specified distribution file. |
| `bundles[].publisher.kind` | The hosting platform of the Trusted Publisher, such as GitHub. |
| `bundles[].publisher.repository` | The source repository identifier (for example, owner/repo) that published the file. |
| `bundles[].publisher.workflow` | The file name of the CI/CD workflow that executed the build and publishing process. |
| `bundles[].publisher.environment` | The deployment environment name declared in the publishing workflow. |
| `bundles[].attestations[].predicate_type` | The URI defining the schema of the attestation predicate. |
| `bundles[].attestations[].subjects[].sha256` | The 64-character hexadecimal SHA-256 hash of the artifact recorded in the attestation subject. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds recording when the provenance data was captured. |

### Notes

- Input project names are automatically normalized according to PEP 503 rules (case-insensitive, treating hyphens, periods, and underscores as identical).
- Exact file names and release versions required for this endpoint can be queried using [pypi/files](/apis/pypi/files) or [pypi/release](/apis/pypi/release).
- If a distribution was uploaded without Trusted Publishing or signed attestations, the endpoint returns `has_provenance: false`.
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/provenance.json`](../../../catalog/models/pypi/provenance.json) · Store page: https://www.sandbase.ai/model/pypi/provenance
