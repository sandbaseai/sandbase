# NVD Search API: pricing, parameters and code examples

`nvd/search` · data API · NIST NVD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are actively exploited (in_kev), or matching words.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nvd/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nvd/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nvd/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nvd/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nvd/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page. Pattern: ^[0-9]{1,8}$.  |
| `cwe_id` | string |  | CWE id, e.g. CWE-79, CWE-917, NVD-CWE-noinfo. Pattern: ^\s*([Cc][Ww][Ee]-[0-9]{1,6}\|[Nn][Vv][Dd]-[Cc][Ww][Ee]-([Oo][Tt][Hh][Ee][Rr]\|[Nn][Oo][Ii][Nn][Ff][Oo]))\s*$.  |
| `in_kev` | boolean |  | Only CVEs in CISA's Known Exploited Vulnerabilities catalog.  |
| `keyword` | string |  | Words that must all appear in the CVE description (NVD keywordSearch).  |
| `cpe_name` | string |  | One full CPE 2.3 name from NVD's CPE dictionary, e.g. cpe:2.3:o:microsoft:windows_10:1607:*:*:*:*:*:*:*. Mutually exclusive with cpe_match.  |
| `cpe_match` | string |  | CPE 2.3 prefix matched against applicability statements, including version ranges: cpe:2.3:a:apache:log4j (all versions) or cpe:2.3:a:apache:log4j:2.14.1 (that version).  |
| `page_size` | number |  | Records per page.  |
| `modified_to` | string |  | Last last-modified day, YYYY-MM-DD (UTC), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `published_to` | string |  | Last publication day, YYYY-MM-DD (UTC), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `api_key_param` | string |  | Optional NVD API key (raises NVD's limit from 5 to 50 requests per 30 seconds). Sent only in the apiKey header; never placed in URLs or output. Pattern: ^[A-Za-z0-9-]{16,64}$.  |
| `is_vulnerable` | boolean |  | With cpe_name, only CVEs where that CPE is itself vulnerable (not just a platform).  |
| `modified_from` | string |  | First last-modified day, YYYY-MM-DD (UTC). Needs modified_to; at most 120 days. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `published_from` | string |  | First publication day, YYYY-MM-DD (UTC). Needs published_to; at most 120 days. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `cvss_v3_severity` | string |  | Only CVEs with this CVSS v3 base severity.  |
| `cvss_v4_severity` | string |  | Only CVEs with this CVSS v4 base severity.  |
| `include_rejected` | boolean |  | Include CVEs NVD lists as Rejected.  |
| `keyword_exact_match` | boolean |  | Match keyword as an exact phrase. Needs keyword.  |

## Details

Search NIST NVD CVE records by keyword, exact CPE name (optionally only where it is vulnerable), CPE prefix match (vendor, product, version), CWE id, CVSS v3 or v4 severity, CISA Known Exploited Vulnerabilities membership, and publication or last-modified date ranges (up to 120 days each). Returns one page (up to 50) of CVE records with CVSS scores, CWEs, the first 25 CPE matches, the KEV flag and dates, and the reference count, oldest publication first, with the total and a cursor. Rejected CVEs are excluded unless asked for. Carries NVD's required notice.

### When to use

Find CVEs affecting a product or version (cpe_match cpe:2.3:a:apache:log4j:2.14.1), with a weakness (CWE-79), that are actively exploited (in_kev), or matching words. Use `cve` for a known id and its full CPE list and references.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nvd/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `api_key_param` | string | No | Optional NVD API key (raises NVD's limit from 5 to 50 requests per 30 seconds). Sent only in the apiKey header; never placed in URLs or output. Pattern: ^[A-Za-z0-9-]{16,64}$. |
| `cpe_match` | string | No | CPE 2.3 prefix matched against applicability statements, including version ranges: cpe:2.3:a:apache:log4j (all versions) or cpe:2.3:a:apache:log4j:2.14.1 (that version). |
| `cpe_name` | string | No | One full CPE 2.3 name from NVD's CPE dictionary, e.g. cpe:2.3:o:microsoft:windows_10:1607:*:*:*:*:*:*:*. Mutually exclusive with cpe_match. |
| `cursor` | string | No | next_cursor from the previous page. Pattern: ^[0-9]{1,8}$. |
| `cvss_v3_severity` | string | No | Only CVEs with this CVSS v3 base severity. |
| `cvss_v4_severity` | string | No | Only CVEs with this CVSS v4 base severity. |
| `cwe_id` | string | No | CWE id, e.g. CWE-79, CWE-917, NVD-CWE-noinfo. Pattern: ^\s*([Cc][Ww][Ee]-[0-9]{1,6}/[Nn][Vv][Dd]-[Cc][Ww][Ee]-([Oo][Tt][Hh][Ee][Rr]/[Nn][Oo][Ii][Nn][Ff][Oo]))\s*$. |
| `in_kev` | boolean | No | Only CVEs in CISA's Known Exploited Vulnerabilities catalog. |
| `include_rejected` | boolean | No | Include CVEs NVD lists as Rejected. |
| `is_vulnerable` | boolean | No | With cpe_name, only CVEs where that CPE is itself vulnerable (not just a platform). |
| `keyword` | string | No | Words that must all appear in the CVE description (NVD keywordSearch). |
| `keyword_exact_match` | boolean | No | Match keyword as an exact phrase. Needs keyword. |
| `modified_from` | string | No | First last-modified day, YYYY-MM-DD (UTC). Needs modified_to; at most 120 days. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `modified_to` | string | No | Last last-modified day, YYYY-MM-DD (UTC), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `page_size` | number | No | Records per page. |
| `published_from` | string | No | First publication day, YYYY-MM-DD (UTC). Needs published_to; at most 120 days. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `published_to` | string | No | Last publication day, YYYY-MM-DD (UTC), inclusive. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "next_cursor": "3",
  "notice": "This product uses the NVD API but is not endorsed or certified by the NVD.",
  "nvd_timestamp": "2026-10-08T01:27:28.206",
  "observed_at_ms": 1791423210643,
  "results": [
    {
      "cpe_match_count": 6,
      "cpe_matches": [
        {
          "configuration": 0,
          "configuration_operator": "AND",
          "criteria": "cpe:2.3:a:redhat:jboss_enterprise_application_platform:4.3.0:*:*:*:*:*:*:*",
          "match_criteria_id": "E82B2AD8-967D-4ABE-982B-87B9DE73F8D6",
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
      "cve_id": "CVE-2010-1871",
      "cve_tags": [],
      "cvss": {
        "base_score": 8.8,
        "base_severity": "HIGH",
        "source": "nvd@nist.gov",
        "type": "Primary",
        "vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H",
        "version": "3.1"
      },
      "cvss_metrics": [
        {
          "base_score": 8.8,
          "base_severity": "HIGH",
          "exploitability_score": 2.8,
          "impact_score": 5.9,
          "source": "nvd@nist.gov",
          "type": "Primary",
          "vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H",
          "version": "3.1"
        }
      ],
      "cwes": [
        {
          "cwe_id": "CWE-917",
          "source": "nvd@nist.gov",
          "type": "Primary"
        }
      ],
      "description": "JBoss Seam 2 (jboss-seam2), as used in JBoss Enterprise Application Platform 4.3.0 for Red Hat Linux, does not properly sanitize inputs for JBoss Expression ...",
      "in_kev": true,
      "kev": {
        "action_due": "2022-06-10",
        "date_added": "2021-12-10",
        "required_action": "Apply updates per vendor instructions.",
        "vulnerability_name": "Red Hat Linux JBoss Seam 2 Remote Code Execution Vulnerability"
      },
      "last_modified": "2026-06-16T23:19:29.840",
      "nvd_url": "https://nvd.nist.gov/vuln/detail/CVE-2010-1871",
      "published": "2010-08-05T13:23:09.477",
      "reference_count": 17,
      "source_identifier": "cve@mitre.org",
      "status": "Analyzed"
    }
  ],
  "source_url": "https://services.nvd.nist.gov/rest/json/cves/2.0?cweId=CWE-917&hasKev&noRejected&resultsPerPage=3&startIndex=0",
  "start_index": 0,
  "total_results": 8
}
```

### Notes

- Data comes from NVD and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nvd/search.json`](../../../catalog/models/nvd/search.json) · Store page: https://www.sandbase.ai/model/nvd/search
