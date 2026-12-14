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

List NIST NVD CVE records published, or modified (new analysis, scores, CPEs, KEV entries, references), in the last 1 to 120 days, optionally only CISA KEV entries or one CVSS v3 severity. Returns one page (up to 50) with CVSS scores, CWEs, the first 25 CPE matches, the KEV flag and the reference count, ordered by publication (oldest first), with the total and a cursor that keeps the same time window. Carries NVD's required notice.

### When to use

Monitoring: what NVD published or changed recently, e.g. critical CVEs modified in the last day. Use `search` for fixed date ranges combined with product or weakness filters.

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

### Notes

- Data comes from NVD and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nvd/recent.json`](../../../catalog/models/nvd/recent.json) · Store page: https://www.sandbase.ai/model/nvd/recent
