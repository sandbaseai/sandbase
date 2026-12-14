# NVD Cve API: pricing, parameters and code examples

`nvd/cve` · data API · NIST NVD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a CVE id (CVE-2021-44228) or an nvd.nist.gov/vuln/detail URL and need its severity, weakness, affected products, exploitation status or advisories.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvd/cve"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nvd/cve', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nvd/cve", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nvd/cve", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nvd/cve` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | An https://nvd.nist.gov/vuln/detail/CVE-... URL. Mutually exclusive with cve_id. Pattern: ^https?://.  |
| `cve_id` | string |  | CVE id, e.g. CVE-2021-44228 (case-insensitive). Give cve_id or url. Pattern: ^\s*[Cc][Vv][Ee]-[0-9]{4}-[0-9]{4,19}\s*$.  |
| `api_key_param` | string |  | Optional NVD API key (raises NVD's limit from 5 to 50 requests per 30 seconds). Sent only in the apiKey header; never placed in URLs or output. Pattern: ^[A-Za-z0-9-]{16,64}$.  |

## Details

This API retrieves a single vulnerability record from the National Vulnerability Database using either a standard CVE identifier or an NVD detail page URL. The returned payload contains detailed severity metrics, associated CWE weaknesses, affected Common Platform Enumeration (CPE) configurations, references, and CISA Known Exploited Vulnerabilities (KEV) data. An optional NVD API key can be supplied to increase downstream request throughput.

### Use cases

- Look up headline CVSS scores and vector strings to prioritize patch management workflows.
- Check whether a reported vulnerability is tracked in the CISA KEV catalog along with required remediation deadlines.
- Evaluate software dependencies against vulnerable CPE match criteria and version ranges.
- Retrieve official vendor advisories and technical exploit links associated with a specific CVE.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nvd/cve" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cve_id": "CVE-2025-0282"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `api_key_param` | string | No | Optional NVD API key (raises NVD's limit from 5 to 50 requests per 30 seconds). Sent only in the apiKey header; never placed in URLs or output. Pattern: ^[A-Za-z0-9-]{16,64}$. |
| `cve_id` | string | No | CVE id, e.g. CVE-2021-44228 (case-insensitive). Give cve_id or url. Pattern: ^\s*[Cc][Vv][Ee]-[0-9]{4}-[0-9]{4,19}\s*$. |
| `url` | string | No | An https://nvd.nist.gov/vuln/detail/CVE-... URL. Mutually exclusive with cve_id. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cve": {
    "cpe_match_count": 11,
    "cpe_matches": [
      {
        "configuration": 0,
        "configuration_operator": null,
        "criteria": "cpe:2.3:a:ivanti:connect_secure:22.7:r2:*:*:*:*:*:*",
        "match_criteria_id": "247E71F8-A03B-4097-B7BF-09F8BF3ED4D6",
        "node_negate": false,
        "node_operator": "OR",
        "version_end_excluding": null,
        "version_end_including": null,
        "version_start_excluding": null,
        "version_start_including": null,
        "vulnerable": true
      }
    ],
    "cpe_matches_truncated": false,
    "cve_id": "CVE-2025-0282",
    "cve_tags": [],
    "cvss": {
      "base_score": 9,
      "base_severity": "CRITICAL",
      "source": "nvd@nist.gov",
      "type": "Primary",
      "vector": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H",
      "version": "3.1"
    },
    "cvss_metrics": [
      {
        "base_score": 9,
        "base_severity": "CRITICAL",
        "exploitability_score": 2.2,
        "impact_score": 6,
        "source": "3c1d8aa1-5a33-4ea4-8992-aadd6440af75",
        "type": "Secondary",
        "vector": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H",
        "version": "3.1"
      }
    ],
    "cwes": [
      {
        "cwe_id": "CWE-121",
        "source": "3c1d8aa1-5a33-4ea4-8992-aadd6440af75",
        "type": "Secondary"
      }
    ],
    "description": "A stack-based buffer overflow in Ivanti Connect Secure before version 22.7R2.5, Ivanti Policy Secure before version 22.7R1.2, and Ivanti Neurons for ZTA gate...",
    "in_kev": true,
    "kev": {
      "action_due": "2025-01-15",
      "date_added": "2025-01-08",
      "required_action": "Apply mitigations as set forth in the CISA instructions linked below to include conducting hunt activities, taking remediation actions if applicable, and app...",
      "vulnerability_name": "Ivanti Connect Secure, Policy Secure, and ZTA Gateways Stack-Based Buffer Overflow Vulnerability"
    },
    "last_modified": "2026-10-01T19:17:15.743",
    "nvd_url": "https://nvd.nist.gov/vuln/detail/CVE-2025-0282",
    "published": "2025-01-08T23:15:09.763",
    "reference_count": 7,
    "references": [
      {
        "source": "3c1d8aa1-5a33-4ea4-8992-aadd6440af75",
        "tags": [
          "Vendor Advisory"
        ],
        "url": "https://forums.ivanti.com/s/article/Security-Advisory-Ivanti-Connect-Secure-Policy-Secure-ZTA-Gateways-CVE-2025-0282-CVE-2025-0283"
      }
    ],
    "source_identifier": "3c1d8aa1-5a33-4ea4-8992-aadd6440af75",
    "status": "Analyzed"
  },
  "notice": "This product uses the NVD API but is not endorsed or certified by the NVD.",
  "nvd_timestamp": "2026-12-14T15:45:30.199",
  "observed_at_ms": 1797263130223,
  "source_url": "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2025-0282"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cve.cve_id` | The standard vulnerability identifier, formatted as CVE-YYYY-NNNN. |
| `cve.status` | The current processing status assigned by NVD, such as Analyzed. |
| `cve.cvss.base_score` | The primary CVSS baseline severity score on a numerical scale from 0.0 to 10.0. |
| `cve.cvss.vector` | The standardized CVSS vector string defining component metrics. |
| `cve.cwes[].cwe_id` | The Common Weakness Enumeration identifier assigned to this vulnerability, such as CWE-121. |
| `cve.cpe_matches[].criteria` | The CPE 2.3 URI string identifying affected hardware, operating systems, or application packages. |
| `cve.in_kev` | A boolean indicating whether the vulnerability is listed in CISA's Known Exploited Vulnerabilities catalog. |
| `cve.kev.action_due` | The remediation due date for federal agencies under CISA KEV requirements, in YYYY-MM-DD format. |
| `cve.references[].url` | An external link to an advisory, exploit documentation, or security announcement. |
| `cve.published` | The initial publication timestamp of the vulnerability in ISO 8601 format. |

### Notes

- You must provide either `cve_id` or `url`, as the two input parameters are mutually exclusive.
- Supplying an `api_key_param` increases upstream NVD rate limits from 5 requests to 50 requests per 30 seconds.
- To discover vulnerability identifiers across broader criteria rather than fetching an individual record, use [nvd/search](/apis/nvd/search) or check [nvd/recent](/apis/nvd/recent).
- Data comes from NVD and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nvd/cve.json`](../../../catalog/models/nvd/cve.json) · Store page: https://www.sandbase.ai/model/nvd/cve
