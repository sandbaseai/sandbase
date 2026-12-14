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

One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or malware), severity, CVSS v3 and v4, the EPSS exploit probability and percentile, CWE ids with names, every affected package with its vulnerable range, first patched version and vulnerable functions, credits (finder, reporter, remediation developer ...), references, the markdown description, and the GitHub review, NVD publication and withdrawal dates. Adds over osv-dev vuln and nvd-nist-gov cve: EPSS, CWE names, credit roles, the advisory type and vulnerable functions in one record. A CVE shared by several GHSA records returns the reviewed one and lists the rest. An unknown id is not_found. CC BY 4.0, attribute GitHub.

### When to use

One GitHub Advisory Database record by GHSA id, CVE id or github.com/advisories URL: type (reviewed, unreviewed or malware), severity, CVSS v3 and v4, the EPSS exploit probability and percentile, CWE ids with names, every affected package with its vulnerable range, first patched version and vulnerable functions, credits (finder, reporter, remediation developer ...), references, the markdown description, and the GitHub review, NVD publication and withdrawal dates. Adds over osv-dev vuln and nvd-nist-gov cve: EPSS, CWE names, credit roles, the advisory type and vulnerable functions in one record. A CVE shared by several GHSA records returns the reviewed one and lists the rest. An unknown id is not_found. CC BY 4.0, attribute GitHub.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cve_id` | string | No | CVE id, for example CVE-2021-44228. Pattern: ^[Cc][Vv][Ee]-\d{4}-\d{4,19}$. |
| `ghsa_id` | string | No | GHSA id, for example GHSA-jfh8-c2jp-5v3q. Pattern: ^[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}$. |
| `url` | string | No | https://github.com/advisories/GHSA-..., the api.github.com/advisories URL, or a repository security advisory URL (looked up in the global database by its GHSA id). Pattern: ^(?:https?://)?(?:www\./api\.)?github\.com/(?:advisories/[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}/security/advisories)/[Gg][Hh][Ss][Aa](?:-[23456789cfghjmpqrvwxCFGHJMPQRVWX]{4}){3}/?(?:[?#].*)?$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory": {
    "credits": [
      {
        "login": "ppkarwasz",
        "type": "analyst"
      }
    ],
    "cve_id": "CVE-2021-44228",
    "cvss_v3": {
      "score": 10,
      "vector_string": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H/E:H"
    },
    "cvss_v4": null,
    "cwes": [
      {
        "cwe_id": "CWE-20",
        "name": "Improper Input Validation"
      }
    ],
    "description": "# Summary\n\nLog4j versions prior to 2.16.0 are subject to a remote code execution vulnerability via the ldap JNDI parser.\nAs per [Apache's Log4j security guid...",
    "epss": {
      "percentage": 0.99999,
      "percentile": 1
    },
    "ghsa_id": "GHSA-jfh8-c2jp-5v3q",
    "github_reviewed_at": "2021-12-10T00:40:41Z",
    "html_url": "https://github.com/advisories/GHSA-jfh8-c2jp-5v3q",
    "identifiers": [
      {
        "type": "GHSA",
        "value": "GHSA-jfh8-c2jp-5v3q"
      }
    ],
    "nvd_published_at": "2021-12-10T10:15:00Z",
    "packages": [
      {
        "ecosystem": "maven",
        "first_patched_version": "2.15.0",
        "name": "org.apache.logging.log4j:log4j-core",
        "vulnerable_functions": [],
        "vulnerable_version_range": ">= 2.13.0, < 2.15.0"
      }
    ],
    "published_at": "2021-12-10T00:40:56Z",
    "references": [
      "https://nvd.nist.gov/vuln/detail/CVE-2021-44228"
    ],
    "repository_advisory_url": null,
    "severity": "critical",
    "source_code_location": "https://github.com/apache/logging-log4j2",
    "summary": "Remote code injection in Log4j",
    "type": "reviewed",
    "updated_at": "2025-10-22T19:13:26Z",
    "withdrawn_at": null
  },
  "attribution": "GitHub Advisory Database (https://github.com/advisories), licensed CC BY 4.0",
  "license": "CC-BY-4.0",
  "observed_at_ms": 1792789824000,
  "other_ghsa_ids": [],
  "source_url": "https://github.com/advisories/GHSA-jfh8-c2jp-5v3q",
  "upstream_requests": 1
}
```

### Notes

- Data comes from GitHub and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/advisory.json`](../../../catalog/models/github/advisory.json) · Store page: https://www.sandbase.ai/model/github/advisory
