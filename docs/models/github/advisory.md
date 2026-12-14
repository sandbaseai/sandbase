# GitHub Advisory API: pricing, parameters and code examples

`github/advisory` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or malware), severity, CVSS v3 and v4, the EPSS exploit probability and percentile, CWE ids with names,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/advisory"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/advisory', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("github/advisory", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "github/advisory", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/github/advisory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | https://github.com/advisories/GHSA-..., the api.github.com/advisories URL, or a repository security advisory URL (looked up in the global database by its GHSA id). Pattern:…  |
| `cve_id` | string |  | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$.  |
| `ghsa_id` | string |  | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$.  |

## Details

This API retrieves a single vulnerability record from the GitHub Advisory Database using a CVE identifier, a GHSA identifier, or a GitHub advisory URL. It returns severity classifications, CVSS and EPSS scoring, CWE categorizations, affected package ecosystems, vulnerable version ranges, and remediation metadata. If a CVE corresponds to multiple GHSA entries, it returns the reviewed advisory and lists the alternative identifiers.

### Use cases

- Audit open-source dependencies by mapping reported CVEs to precise vulnerable version ranges and patch releases.
- Evaluate exploit likelihood in vulnerability triage using the provided EPSS score and percentile.
- Automate security patch validation by pulling affected package names, ecosystems, and vulnerable functions.
- Cross-reference public security disclosures between CVE IDs and GitHub Security Advisory (GHSA) records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cve_id": "CVE-2026-130175"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cve_id` | string | No | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$. |
| `ghsa_id` | string | No | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$. |
| `url` | string | No | https://github.com/advisories/GHSA-..., the api.github.com/advisories URL, or a repository security advisory URL (looked up in the global database by its GHSA id). Pattern: ^(?:https?://)?(?:www\./api\.)?github\.com/(?:advisories/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}/security/advisories)/[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}/?(?:[?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory": {
    "credits": [
      {
        "login": "vitasec",
        "type": "reporter"
      }
    ],
    "cve_id": "CVE-2026-130175",
    "cvss_v3": {
      "score": 8.5,
      "vector_string": "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:N/I:H/A:L"
    },
    "cvss_v4": null,
    "cwes": [
      {
        "cwe_id": "CWE-639",
        "name": "Authorization Bypass Through User-Controlled Key"
      }
    ],
    "description": "### Summary\nAn authorization regression introduced in v8.7.0 allows any active user with **no company\nmembership** (empty `company_user` pivot) to pass the c...",
    "epss": {
      "percentage": 0.00878,
      "percentile": 0.60595
    },
    "ghsa_id": "GHSA-8hq6-r8cw-gqwh",
    "github_reviewed_at": "2026-12-12T00:23:21Z",
    "html_url": "https://github.com/advisories/GHSA-8hq6-r8cw-gqwh",
    "identifiers": [
      {
        "type": "GHSA",
        "value": "GHSA-8hq6-r8cw-gqwh"
      }
    ],
    "nvd_published_at": "2026-12-09T20:23:34Z",
    "packages": [
      {
        "ecosystem": "composer",
        "first_patched_version": "8.8.0",
        "name": "snipe/snipe-it",
        "vulnerable_functions": [],
        "vulnerable_version_range": ">= 8.7.0, < 8.8.0"
      }
    ],
    "published_at": "2026-12-12T00:23:21Z",
    "references": [
      "https://github.com/grokability/snipe-it/security/advisories/GHSA-8hq6-r8cw-gqwh"
    ],
    "repository_advisory_url": "https://api.github.com/repos/grokability/snipe-it/security-advisories/GHSA-8hq6-r8cw-gqwh",
    "severity": "high",
    "source_code_location": "https://github.com/grokability/snipe-it",
    "summary": "Snipe-IT: FMCS tenant isolation bypass for company-less users — regression of GHSA-jqgw-vpjc-86fc via Company::isCurrentUserHasAccess()",
    "type": "reviewed",
    "updated_at": "2026-12-12T00:23:24Z",
    "withdrawn_at": null
  },
  "attribution": "GitHub Advisory Database (https://github.com/advisories), licensed CC BY 4.0",
  "license": "CC-BY-4.0",
  "observed_at_ms": 1797239259414,
  "other_ghsa_ids": [],
  "source_url": "https://github.com/advisories/GHSA-8hq6-r8cw-gqwh",
  "upstream_requests": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `advisory.ghsa_id` | The unique GitHub Security Advisory identifier in the GHSA-xxxx-xxxx-xxxx format. |
| `advisory.cve_id` | The Common Vulnerabilities and Exposures identifier associated with the advisory, such as CVE-2026-130175. |
| `advisory.severity` | The qualitative severity level assigned to the vulnerability, such as low, medium, high, or critical. |
| `advisory.cvss_v3.score` | The CVSS v3 base severity score, expressed as a float from 0.0 to 10.0. |
| `advisory.epss.percentage` | The Exploit Prediction Scoring System probability score between 0.0 and 1.0. |
| `advisory.cwes[].name` | The descriptive Common Weakness Enumeration name corresponding to the assigned cwe_id. |
| `advisory.packages[].vulnerable_version_range` | The version range condition string defining which releases of the package contain the vulnerability. |
| `advisory.packages[].first_patched_version` | The earliest version string of the package where the vulnerability has been remediated. |
| `advisory.type` | The review classification of the advisory, indicating whether it is reviewed, unreviewed, or malware. |
| `other_ghsa_ids` | A list of additional GHSA identifiers mapped to the requested CVE if multiple advisories exist. |

### Notes

- Requests must supply one identifier via `cve_id`, `ghsa_id`, or `url`; unrecognized identifiers return a `not_found` error.
- Data returned by this endpoint is sourced under the CC BY 4.0 license and requires attribution to the GitHub Advisory Database.
- To search for security notices across repositories or ecosystems instead of looking up by identifier, use [github/search-advisories](/apis/github/search-advisories).
- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/advisory.json`](../../../catalog/models/github/advisory.json) · Store page: https://www.sandbase.ai/model/github/advisory
