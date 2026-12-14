# PyPI Project API: pricing, parameters and code examples

`pypi/project` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up a Python package by name or pasted pypi.org URL: what it is, who posts it, which Python versions and dependencies it needs, which versions exist, and whether the current release has advisories.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves metadata, release history, and security advisory details for a Python package on PyPI. It accepts a package name or a full pypi.org URL, with an optional flag to include the project's README description.

### Use cases

- Verify Python version constraints and runtime dependencies before adding a library to a project.
- Check whether the current release has reported vulnerabilities or has been yanked.
- Inspect downloadable artifact hashes and file sizes for secure dependency verification.
- Audit release history to track version cadence and upload dates across past versions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/project" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"project": "requests"}'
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
  "author": null,
  "author_email": "Kenneth Reitz <me@kennethreitz.org>",
  "classifiers": [
    "Development Status :: 5 - Production/Stable"
  ],
  "description_content_type": "text/markdown",
  "files": [
    {
      "blake2b_256": "a0f4c67b0b3f1b9245e8d266f0f112c500d50e5b4e83cb6f3b71b6528104182a",
      "filename": "requests-2.34.2-py3-none-any.whl",
      "md5": "cc4287951c320ff794e5e183c7a91f85",
      "packagetype": "bdist_wheel",
      "python_version": "py3",
      "requires_python": ">=3.10",
      "sha256": "2a0d60c172f83ac6ab31e4554906c0f3b3588d37b5cb939b1c061f4907e278e0",
      "size": 73075,
      "upload_time": "2026-05-14T19:25:26.443000Z",
      "url": "https://files.pythonhosted.org/packages/a0/f4/c67b0b3f1b9245e8d266f0f112c500d50e5b4e83cb6f3b71b6528104182a/requests-2.34.2-py3-none-any.whl",
      "yanked": false,
      "yanked_reason": null
    }
  ],
  "home_page": null,
  "keywords": null,
  "last_serial": 37059094,
  "license": "Apache-2.0",
  "license_expression": null,
  "license_files": [
    "LICENSE"
  ],
  "maintainer": null,
  "maintainer_email": "Ian Stapleton Cordasco <graffatcolmingov@gmail.com>, Nate Prewitt <nate.prewitt@gmail.com>",
  "name": "requests",
  "normalized_name": "requests",
  "observed_at_ms": 1797262563003,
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
  "release_url": "https://pypi.org/project/requests/2.34.2/",
  "requires_dist": [
    "charset_normalizer<4,>=2"
  ],
  "requires_python": ">=3.10",
  "source_url": "https://pypi.org/pypi/requests/json",
  "summary": "Python HTTP for Humans.",
  "version": "2.34.2",
  "version_count": 163,
  "versions": [
    {
      "file_count": 0,
      "upload_time": null,
      "version": "0.0.1",
      "yanked": false
    }
  ],
  "vulnerabilities": [],
  "yanked": false,
  "yanked_reason": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `name` | The PyPI project name as registered. |
| `version` | The latest published version string of the package. |
| `requires_python` | The Python version specification required to run the package, such as '>=3.10'. |
| `requires_dist[]` | Package dependency specification strings for installation, including version bounds and environment markers. |
| `files[].sha256` | SHA-256 cryptographic digest of the downloadable distribution file. |
| `files[].size` | Size of the downloadable distribution file in bytes. |
| `versions[].version` | Historical release version string for the package. |
| `versions[].file_count` | Number of downloadable distribution files associated with the historical release. |
| `yanked` | Boolean indicating whether the latest release has been yanked by maintainers. |

### Notes

- Project names are normalized according to PEP 503 rules, treating dashes, underscores, and dots as equivalent without case sensitivity.
- Pass either 'project' or 'url'; input URLs accept standard project pages like 'https://pypi.org/project/{name}/' or JSON endpoint URLs.
- Setting 'include_description' to true includes the full raw README content, which significantly increases payload size.
- To look up distribution files or metadata for a specific non-latest version, use [pypi/release](/apis/pypi/release) or [pypi/files](/apis/pypi/files).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/project.json`](../../../catalog/models/pypi/project.json) · Store page: https://www.sandbase.ai/model/pypi/project
