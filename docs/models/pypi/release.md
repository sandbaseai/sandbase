# PyPI Release API: pricing, parameters and code examples

`pypi/release` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Check a specific version: dependency pins, Python compatibility, wheels/sdist available with hashes, whether it was yanked, and advisories for that exact version.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/release", "project": "requests", "version": "2.32.3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/release', {'project': 'requests', 'version': '2.32.3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/release", {
  "project": "requests",
  "version": "2.32.3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/release", sandbase.Params{
	"project": "requests",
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

This API retrieves metadata, distribution files, and known security advisories for a specific release version of a PyPI package. It requires a package name and a valid PEP 440 version string, with an optional flag to include the project's long description. The response provides dependency constraints, Python compatibility rules, cryptographic file hashes, and vulnerability details.

### Use cases

- Verify file integrity and checksums against PyPI distribution artifacts during automated builds.
- Check whether a pinned dependency version has been yanked or marked with security advisories.
- Extract direct dependency requirements and supported Python version ranges before installation.
- Enumerate downloadable wheel and sdist files alongside their upload timestamps and package types.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/release" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"project": "requests", "version": "2.32.3"}'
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
  "author": "Kenneth Reitz",
  "author_email": "me@kennethreitz.org",
  "classifiers": [
    "Development Status :: 5 - Production/Stable"
  ],
  "description_content_type": "text/markdown",
  "files": [
    {
      "blake2b_256": "f99b335f9764261e915ed497fcdeb11df5dfd6f7bf257d4a6a2a686d80da4d54",
      "filename": "requests-2.32.3-py3-none-any.whl",
      "md5": "83d50f7980b330c48f3bfe86372adcca",
      "packagetype": "bdist_wheel",
      "python_version": "py3",
      "requires_python": ">=3.8",
      "sha256": "70761cfe03c773ceb22aa2f671b4757976145175cdfca038c02654d061d6dcc6",
      "size": 64928,
      "upload_time": "2024-05-29T15:37:47.027275Z",
      "url": "https://files.pythonhosted.org/packages/f9/9b/335f9764261e915ed497fcdeb11df5dfd6f7bf257d4a6a2a686d80da4d54/requests-2.32.3-py3-none-any.whl",
      "yanked": false,
      "yanked_reason": null
    }
  ],
  "home_page": "https://requests.readthedocs.io",
  "keywords": null,
  "last_serial": 37059094,
  "license": "Apache-2.0",
  "license_expression": null,
  "license_files": null,
  "maintainer": null,
  "maintainer_email": null,
  "name": "requests",
  "normalized_name": "requests",
  "observed_at_ms": 1797262530916,
  "project_url": "https://pypi.org/project/requests/",
  "project_urls": [
    {
      "label": "Documentation",
      "url": "https://requests.readthedocs.io"
    }
  ],
  "provides_extra": [
    "security"
  ],
  "release_url": "https://pypi.org/project/requests/2.32.3/",
  "requires_dist": [
    "charset-normalizer<4,>=2"
  ],
  "requires_python": ">=3.8",
  "source_url": "https://pypi.org/pypi/requests/2.32.3/json",
  "summary": "Python HTTP for Humans.",
  "version": "2.32.3",
  "vulnerabilities": [
    {
      "aliases": [
        "CVE-2024-47081"
      ],
      "details": "### Impact\n\nDue to a URL parsing issue, Requests releases prior to 2.32.4 may leak .netrc credentials to third parties for specific maliciously-crafted URLs....",
      "fixed_in": [
        "2.32.4"
      ],
      "id": "GHSA-9hjg-9r4m-mvj7",
      "link": "https://osv.dev/vulnerability/GHSA-9hjg-9r4m-mvj7",
      "source": "osv",
      "summary": null,
      "withdrawn": null
    }
  ],
  "yanked": false,
  "yanked_reason": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `requires_python` | The Python version specification required to install and run this release, formatted as a PEP 440 version specifier. |
| `requires_dist[]` | The package dependencies declared for this release, including version bounds and environment markers. |
| `yanked` | A boolean indicating whether this specific release has been yanked by maintainers from the registry. |
| `files[].filename` | The name of the distribution file artifact, such as a wheel or source tarball. |
| `files[].sha256` | The hex-encoded SHA-256 hash used to verify the integrity of the release file. |
| `files[].size` | The size of the distribution file measured in bytes. |
| `files[].upload_time` | The ISO 8601 UTC timestamp recording when the distribution file was uploaded to PyPI. |
| `vulnerabilities[].id` | The vulnerability identifier for an advisory affecting this release, such as a GHSA or CVE ID. |
| `vulnerabilities[].fixed_in[]` | A list of release versions that resolve the associated vulnerability advisory. |

### Notes

- The `project` parameter applies PEP 503 normalization, treating case differences and the characters `.`, `-`, and `_` as interchangeable.
- The `version` parameter requires an exact PEP 440 string match; fuzzy matching or range queries are not supported.
- To inspect overall project-level information or list all available versions rather than a single release, use [pypi/project](/apis/pypi/project), or inspect distribution files directly across releases via [pypi/files](/apis/pypi/files).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/release.json`](../../../catalog/models/pypi/release.json) · Store page: https://www.sandbase.ai/model/pypi/release
