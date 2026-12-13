# GitHub Search Advisories API: pricing, parameters and code examples

`github/search-advisories` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by ecosystem, severity, CVE, CWE ids, affected packages (name or name@version, up to 100), withdrawal, and…

## Pricing

- **$0.01 per call** (USD)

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
| `updated` | string |  | Last update date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}\|\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$.  |
| `modified` | string |  | Publication or update date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}\|\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$.  |
| `per_page` | number |  | Per page.  |
| `severity` | string |  | Severity.  |
| `direction` | string |  | Direction.  |
| `ecosystem` | string |  | Package ecosystem. pip is PyPI, rust is crates.io, composer is Packagist, actions is GitHub Actions.  |
| `published` | string |  | Publication date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}\|\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$.  |
| `is_withdrawn` | boolean |  | true: only withdrawn advisories; false: only active ones.  |

## Details

Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by ecosystem, severity, CVE, CWE ids, affected packages (name or name@version, up to 100), withdrawal, and publication, update or modification date ranges, sorted by publication, update, EPSS percentage or EPSS percentile, ascending or descending. Returns one cursor page (up to 100) of advisories with severity, CVSS, EPSS, CWEs, affected package ranges, vulnerable functions and credits; descriptions come from advisory. Adds over osv-dev (package/version lookups) and nvd-nist-gov (CVE keyword search): ecosystem, severity, CWE and date browsing with EPSS sorting, and the unreviewed and malware corpora. GitHub's EPSS value filters match exact values only, so rank by EPSS with sort instead. CC BY 4.0, attribute GitHub.

### When to use

Browse and filter the GitHub Advisory Database: reviewed, unreviewed (NVD-imported) or malware advisories by ecosystem, severity, CVE, CWE ids, affected packages (name or name@version, up to 100), withdrawal, and publication, update or modification date ranges, sorted by publication, update, EPSS percentage or EPSS percentile, ascending or descending. Returns one cursor page (up to 100) of advisories with severity, CVSS, EPSS, CWEs, affected package ranges, vulnerable functions and credits; descriptions come from advisory. Adds over osv-dev (package/version lookups) and nvd-nist-gov (CVE keyword search): ecosystem, severity, CWE and date browsing with EPSS sorting, and the unreviewed and malware corpora. GitHub's EPSS value filters match exact values only, so rank by EPSS with sort instead. CC BY 4.0, attribute GitHub.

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
| `modified` | string | No | Publication or update date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$. |
| `per_page` | number | No | Per page. |
| `published` | string | No | Publication date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$. |
| `severity` | string | No | Severity. |
| `sort` | string | No | Sort. |
| `type` | string | No | reviewed (GitHub-curated, the default), unreviewed (imported from NVD, often without packages) or malware. |
| `updated` | string | No | Last update date: YYYY-MM-DD, >=YYYY-MM-DD (also >, <, <=) or YYYY-MM-DD..YYYY-MM-DD. Pattern: ^(?:(?:[<>]=?)?\d{4}-\d{2}-\d{2}/\d{4}-\d{2}-\d{2}\.\.\d{4}-\d{2}-\d{2})$. |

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
  "observed_at_ms": 1797128310413,
  "per_page": 30,
  "source_url": "https://github.com/advisories?query=type%3Areviewed%20sort%3Apublished-desc",
  "upstream_requests": 1
}
```

### Notes

- Data comes from GitHub through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/search-advisories.json`](../../../catalog/models/github/search-advisories.json) · Store page: https://www.sandbase.ai/model/github/search-advisories
