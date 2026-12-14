# NVD Recent API: pricing, parameters and code examples

`nvd/recent` · data API · NIST NVD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Monitoring: what NVD published or changed recently, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvd/recent"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nvd/recent', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nvd/recent", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nvd/recent", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nvd/recent` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | number |  | Window length in days, ending now.  |
| `change` | string |  | modified lists CVEs whose NVD record changed in the window; published lists newly published CVEs.  |
| `cursor` | string |  | next_cursor from the previous page; pass the same change and filters. Pattern: ^[0-9]{1,8}\.[0-9]{1,15}\.[0-9]{1,15}$.  |
| `in_kev` | boolean |  | Only CVEs in CISA's Known Exploited Vulnerabilities catalog.  |
| `page_size` | number |  | Records per page.  |
| `api_key_param` | string |  | Optional NVD API key (raises NVD's limit from 5 to 50 requests per 30 seconds). Sent only in the apiKey header; never placed in URLs or output. Pattern: ^[A-Za-z0-9-]{16,64}$.  |
| `cvss_v3_severity` | string |  | Only CVEs with this CVSS v3 base severity.  |
| `include_rejected` | boolean |  | Include CVEs NVD lists as Rejected.  |

## Details

Returns recent NIST National Vulnerability Database (NVD) CVE records that were published or modified within a rolling window of 1 to 120 days. You can specify the window length in days, filter by newly published versus modified records, and optionally restrict results by CVSS v3 severity or CISA Known Exploited Vulnerabilities (KEV) status. Each response includes one page of vulnerabilities with CVSS metrics, CWE tags, affected CPE matches, and cursor information for pagination.

### Use cases

- Alert on critical severity vulnerabilities modified in the NVD within the past 24 hours.
- Ingest newly published CVE entries daily to keep an internal security database up to date.
- Track newly added or updated records that appear in CISA's Known Exploited Vulnerabilities catalog.
- Monitor recent metadata and score revisions for existing CVEs without re-indexing the entire database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nvd/recent" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `api_key_param` | string | No | Optional NVD API key (raises NVD's limit from 5 to 50 requests per 30 seconds). Sent only in the apiKey header; never placed in URLs or output. Pattern: ^[A-Za-z0-9-]{16,64}$. |
| `change` | string | No | modified lists CVEs whose NVD record changed in the window; published lists newly published CVEs. |
| `cursor` | string | No | next_cursor from the previous page; pass the same change and filters. Pattern: ^[0-9]{1,8}\.[0-9]{1,15}\.[0-9]{1,15}$. |
| `cvss_v3_severity` | string | No | Only CVEs with this CVSS v3 base severity. |
| `days` | number | No | Window length in days, ending now. |
| `in_kev` | boolean | No | Only CVEs in CISA's Known Exploited Vulnerabilities catalog. |
| `include_rejected` | boolean | No | Include CVEs NVD lists as Rejected. |
| `page_size` | number | No | Records per page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "next_cursor": "10.1797110568723.1797196968723",
  "notice": "This product uses the NVD API but is not endorsed or certified by the NVD.",
  "nvd_timestamp": "2026-12-13T21:22:48.799",
  "observed_at_ms": 1797196968861,
  "results": [
    {
      "cpe_match_count": 0,
      "cpe_matches": [],
      "cpe_matches_truncated": false,
      "cve_id": "CVE-2024-1139",
      "cve_tags": [],
      "cvss": {
        "base_score": 7.7,
        "base_severity": "HIGH",
        "source": "secalert@redhat.com",
        "type": "Secondary",
        "vector": "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N",
        "version": "3.1"
      },
      "cvss_metrics": [
        {
          "base_score": 7.7,
          "base_severity": "HIGH",
          "exploitability_score": 3.1,
          "impact_score": 4,
          "source": "secalert@redhat.com",
          "type": "Secondary",
          "vector": "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N",
          "version": "3.1"
        }
      ],
      "cwes": [
        {
          "cwe_id": "CWE-200",
          "source": "secalert@redhat.com",
          "type": "Secondary"
        }
      ],
      "description": "A credentials leak vulnerability was found in the cluster monitoring operator in OCP.  This issue may allow a remote attacker who has basic login credentials...",
      "in_kev": false,
      "kev": null,
      "last_modified": "2026-12-13T02:17:55.200",
      "nvd_url": "https://nvd.nist.gov/vuln/detail/CVE-2024-1139",
      "published": "2024-04-25T17:15:47.650",
      "reference_count": 12,
      "source_identifier": "secalert@redhat.com",
      "status": "Deferred"
    }
  ],
  "source_url": "https://services.nvd.nist.gov/rest/json/cves/2.0?lastModStartDate=2026-12-12T21%3A22%3A48.723Z&lastModEndDate=2026-12-13T21%3A22%3A48.723Z&noRejected&results...",
  "start_index": 0,
  "total_results": 207,
  "window": {
    "change": "modified",
    "from": "2026-12-12T21:22:48.723Z",
    "to": "2026-12-13T21:22:48.723Z"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of CVE records returned in the current page. |
| `next_cursor` | Opaque cursor string required to fetch the next page of results while preserving the same time window. |
| `total_results` | Total number of CVE records matching the selected change type and filters within the time window. |
| `window.change` | The change type applied to the window, either 'modified' or 'published'. |
| `results[].cve_id` | The standard CVE identifier for the vulnerability, such as 'CVE-2024-1139'. |
| `results[].cvss.base_score` | The primary CVSS numerical base score on a scale from 0.0 to 10.0. |
| `results[].cwes[].cwe_id` | Common Weakness Enumeration identifier associated with the vulnerability, such as 'CWE-200'. |
| `results[].cpe_matches[].criteria` | CPE 2.3 formatted string identifying an affected platform, application, or hardware version. |
| `results[].in_kev` | Boolean flag indicating whether the vulnerability is listed in CISA's Known Exploited Vulnerabilities catalog. |
| `results[].last_modified` | ISO 8601 timestamp of when the CVE record was last updated in the NVD. |

### Notes

- Use `next_cursor` alongside the exact same query parameters from the initial request to iterate through subsequent pages.
- Up to 50 records are returned per page, and individual records include at most the first 25 matching CPE entries.
- Results are ordered by publication date with oldest first within the requested window.
- For complex queries combining fixed historical date ranges, vendor names, or specific CWEs, use [nvd/search](/apis/nvd/search), or retrieve single records by identifier using [nvd/cve](/apis/nvd/cve).
- Data comes from NVD and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nvd/recent.json`](../../../catalog/models/nvd/recent.json) · Store page: https://www.sandbase.ai/model/nvd/recent
