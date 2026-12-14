# GitHub Search Advisories API: pricing, parameters and code examples

`github/search-advisories` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by ecosystem, severity, CVE, CWE ids, affected packages (name or name@version, up to 100), withdrawal, and…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/search-advisories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/search-advisories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/search-advisories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/search-advisories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/search-advisories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cwes` | array |  | CWE ids such as CWE-79 or 79; matches advisories with any of them.  |
| `sort` | string |  | Sort.  |
| `type` | string |  | reviewed (GitHub-curated, the default), unreviewed (imported from NVD, often without packages) or malware.  |
| `cursor` | string |  | next_cursor from the previous page. Pattern: ^[A-Za-z0-9+/=%_-]+$.  |
| `cve_id` | string |  | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$.  |
| `affects` | array |  | Package names or name@version (Maven as group:artifact, Go as module path); matches advisories affecting any of them.  |
| `updated` | string |  | Last change date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}\|\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$.  |
| `modified` | string |  | Publication or change date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}\|\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$.  |
| `per_page` | number |  | Per page.  |
| `severity` | string |  | Severity.  |
| `direction` | string |  | Direction.  |
| `ecosystem` | string |  | Package ecosystem. pip is PyPI, rust is crates.io, composer is Packagist, actions is GitHub Actions.  |
| `published` | string |  | Publication date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}\|\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$.  |
| `is_withdrawn` | boolean |  | true: only withdrawn advisories; false: only active ones.  |

## Details

This API searches and filters the GitHub Advisory Database for reviewed, unreviewed, or malware security advisories. It accepts criteria including affected package names or versions, CVE identifiers, CWE IDs, ecosystems, severity levels, and publication or modification date ranges.

### Use cases

- Audit project dependency manifests against known advisories for specific package ecosystems.
- Monitor newly published high or critical severity advisories within a specific CWE classification.
- Look up affected version ranges and initial patched releases for a specific compromised package.
- Scan for active malware packages across ecosystems to block malicious dependencies in CI pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/search-advisories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `affects` | array<string> | No | Package names or name@version (Maven as group:artifact, Go as module path); matches advisories affecting any of them. |
| `cursor` | string | No | next_cursor from the previous page. Pattern: ^[A-Za-z0-9+/=%_-]+$. |
| `cve_id` | string | No | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$. |
| `cwes` | array<string> | No | CWE ids such as CWE-79 or 79; matches advisories with any of them. |
| `direction` | string | No | Direction. |
| `ecosystem` | string | No | Package ecosystem. pip is PyPI, rust is crates.io, composer is Packagist, actions is GitHub Actions. |
| `is_withdrawn` | boolean | No | true: only withdrawn advisories; false: only active ones. |
| `modified` | string | No | Publication or change date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$. |
| `per_page` | number | No | Per page. |
| `published` | string | No | Publication date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$. |
| `severity` | string | No | Severity. |
| `sort` | string | No | Sort. |
| `type` | string | No | reviewed (GitHub-curated, the default), unreviewed (imported from NVD, often without packages) or malware. |
| `updated` | string | No | Last change date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisories": [
    {
      "credits": [],
      "cve_id": null,
      "cvss_v3": null,
      "cvss_v4": {
        "score": 7.7,
        "vector_string": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
      },
      "cwes": [
        {
          "cwe_id": "CWE-346",
          "name": "Origin Validation Error"
        }
      ],
      "epss": null,
      "ghsa_id": "GHSA-qw8j-4xj7-6f28",
      "github_reviewed_at": "2026-12-12T00:40:34Z",
      "html_url": "https://github.com/advisories/GHSA-qw8j-4xj7-6f28",
      "identifiers": [
        {
          "type": "GHSA",
          "value": "GHSA-qw8j-4xj7-6f28"
        }
      ],
      "nvd_published_at": null,
      "packages": [
        {
          "ecosystem": "npm",
          "first_patched_version": "1.48.0",
          "name": "convex",
          "vulnerable_functions": [],
          "vulnerable_version_range": ">= 1.41.0, < 1.48.0"
        }
      ],
      "published_at": "2026-12-12T00:40:34Z",
      "repository_advisory_url": "https://api.github.com/repos/convex/convex-backend/security-advisories/GHSA-qw8j-4xj7-6f28",
      "severity": "high",
      "source_code_location": "https://github.com/convex/convex-backend",
      "summary": "convex: DNS rebinding can execute code on a developer’s computer in anonymous mode",
      "type": "reviewed",
      "updated_at": "2026-12-12T00:40:37Z",
      "withdrawn_at": null
    }
  ],
  "attribution": "GitHub Advisory Database (https://github.com/advisories), licensed CC BY 4.0",
  "count": 30,
  "filter": {
    "affects": [],
    "cve_id": null,
    "cwes": [],
    "direction": "desc",
    "ecosystem": null,
    "is_withdrawn": null,
    "modified": null,
    "published": null,
    "severity": null,
    "sort": "published",
    "type": "reviewed",
    "updated": null
  },
  "license": "CC-BY-4.0",
  "next_cursor": "Y3Vyc29yOnYyOpK0MjAyNi0xMi0xMVQyMjoxOTozNFrOAAh3Tw%3D%3D",
  "observed_at_ms": 1797184403599,
  "per_page": 30,
  "source_url": "https://github.com/advisories?query=type%3Areviewed%20sort%3Apublished-desc",
  "upstream_requests": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `advisories[].ghsa_id` | The unique GitHub Security Advisory identifier, such as GHSA-qw8j-4xj7-6f28. |
| `advisories[].severity` | The qualitative severity level assigned to the advisory, such as low, medium, high, or critical. |
| `advisories[].cvss_v4.score` | CVSS version 4.0 base score on a scale from 0.0 to 10.0, or null if not evaluated under CVSS v4. |
| `advisories[].cwes[].cwe_id` | Common Weakness Enumeration identifier, such as CWE-346. |
| `advisories[].packages[].name` | The name of the affected software package. |
| `advisories[].packages[].vulnerable_version_range` | Text expression representing the affected version ranges, such as '>= 1.41.0, < 1.48.0'. |
| `advisories[].packages[].first_patched_version` | The earliest version string that contains a fix, or null if no patched version exists. |
| `next_cursor` | Opaque cursor string to pass into the cursor parameter to retrieve the next page of results. |

### Notes

- Date parameters (published, updated, modified) accept YYYY-MM-DD, comparison operators like >=YYYY-MM-DD, or range intervals formatted as YYYY-MM-DD..YYYY-MM-DD.
- Pagination uses cursor-based navigation; pass the returned next_cursor value into the cursor request field for consecutive pages.
- To look up a single known vulnerability by identifier or investigate flagged packages directly, see [github/advisory](/apis/github/advisory) and [github/malware-advisories](/apis/github/malware-advisories).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-advisories.json`](../../../catalog/models/github/search-advisories.json) · Store page: https://www.sandbase.ai/model/github/search-advisories
