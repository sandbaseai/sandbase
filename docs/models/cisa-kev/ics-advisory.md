# CISA KEV Ics Advisory API: pricing, parameters and code examples

`cisa-kev/ics-advisory` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an ICSA-/ICSMA- id (ICSA-24-284-20) or a cisa.gov/news-events/ics-advisories or ics-medical-advisories URL and need affected OT or medical device versions, fixes and mitigations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/ics-advisory"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/ics-advisory', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/ics-advisory", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/ics-advisory", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/ics-advisory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A cisa.gov ICS or ICS medical advisory page, e.g. https://www.cisa.gov/news-events/ics-advisories/icsa-24-284-20, or a cisagov/CSAF file URL on github.com or raw.githubusercontent.com. Pattern: ^https?://.  |
| `advisory_id` | string |  | ICSA-24-284-20 or ICSMA-24-249-01 (case-insensitive). Give advisory_id or url. Pattern: ^\s*[Ii][Cc][Ss]([Aa]\|[Mm][Aa])-[0-9]{2}-[0-9]{3}-[0-9]{2}[A-Za-z]?(-[0-9]{1,2})?\s*$.  |

## Details

This API retrieves normalized CISA Industrial Control Systems (ICSA) and ICS Medical (ICSMA) advisories derived from CISA's CSAF 2.0 documents. It returns affected product models, firmware version ranges, associated CVEs, CVSS scores, vendor remediations, and critical infrastructure sectors. Requests accept either an advisory identifier or an advisory web or CSAF URL.

### Use cases

- Determine exact firmware version ranges and vendor fixes for medical or operational technology equipment.
- Map published CVEs to specific critical infrastructure sectors and affected deployment regions.
- Extract CISA-recommended mitigations and workarounds for industrial devices when patches cannot be immediately deployed.
- Ingest structured vulnerability metadata, including CVSS and SSVC vectors, into OT asset management systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/ics-advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"advisory_id": "ICSMA-26-344-01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | No | ICSA-24-284-20 or ICSMA-24-249-01 (case-insensitive). Give advisory_id or url. Pattern: ^\s*[Ii][Cc][Ss]([Aa]/[Mm][Aa])-[0-9]{2}-[0-9]{3}-[0-9]{2}[A-Za-z]?(-[0-9]{1,2})?\s*$. |
| `url` | string | No | A cisa.gov ICS or ICS medical advisory page, e.g. https://www.cisa.gov/news-events/ics-advisories/icsa-24-284-20, or a cisagov/CSAF file URL on github.com or raw.githubusercontent.com. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory": {
    "acknowledgments": [
      {
        "names": [
          "An anonymous researcher"
        ],
        "organization": null,
        "summary": "reported these vulnerabilities to CISA"
      }
    ],
    "advisory_url": "https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-344-01",
    "countries": [
      "Worldwide"
    ],
    "csaf_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-344-01.json",
    "current_release_date": "2026-12-10T06:00:00.000000Z",
    "headquarters": "China",
    "id": "ICSMA-26-344-01",
    "initial_release_date": "2026-12-10T06:00:00.000000Z",
    "kind": "ics_medical",
    "legal_notices": [
      {
        "text": "This product is provided subject to this Notification (https://www.cisa.gov/notification) and this Privacy & Use policy (https://www.cisa.gov/privacy-policy).",
        "title": "Legal Notice and Terms of Use"
      }
    ],
    "max_cvss_v3": {
      "base_score": 7.5,
      "severity": "HIGH"
    },
    "products": [
      {
        "family": null,
        "name": "Mindray TE7 Max <=5.9.0",
        "product": "TE7 Max",
        "product_id": "CSAFPID-0001",
        "vendor": "Mindray",
        "version": "<=5.9.0",
        "version_kind": "range"
      }
    ],
    "prose_withheld": false,
    "recommended_practices": [
      "CISA recommends users take defensive measures to minimize the risk of exploitation of these vulnerabilities."
    ],
    "references": [
      {
        "summary": "Recommended Practices",
        "url": "https://www.cisa.gov/uscert/ics/alerts/ICS-ALERT-10-301-01"
      }
    ],
    "revision_history": [
      {
        "date": "2026-12-10T06:00:00.000000Z",
        "number": "1",
        "summary": "Initial Publication"
      }
    ],
    "risk_evaluation": "Successful exploitation of these vulnerabilities could allow an attacker to utilize an insecure update mechanism, obtain sensitive information, and use hard-...",
    "sectors": [
      "Healthcare and Public Health"
    ],
    "status": "final",
    "title": "Mindray TE5, TE7, TE7 Max Ultrasound Machines",
    "tlp": "WHITE",
    "vendors": [
      "Mindray"
    ],
    "version": "1",
    "vulnerabilities": [
      {
        "cve": "CVE-2026-130825",
        "cvss_v2": null,
        "cvss_v3": {
          "base_score": 7.5,
          "severity": "HIGH",
          "vector": "CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:H/A:H",
          "version": "3.1"
        },
        "cvss_v4": {
          "base_score": null,
          "severity": null,
          "vector": "CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
        },
        "cwe": {
          "id": "CWE-494",
          "name": "Download of Code Without Integrity Check"
        },
        "fixed": [],
        "known_affected": [
          "Mindray TE5 >=5.0.0|<=5.9.0"
        ],
        "known_not_affected": [],
        "references": [
          {
            "summary": "www.first.org",
            "url": "https://www.first.org/cvss/calculator/4.0#CVSS:4.0/AV:N/AC:L/AT:P/PR:N/UI:P/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N"
          }
        ],
        "remediations": [
          {
            "category": "vendor_fix",
            "details": "Mindray recommends users update TE5, TE7, and TE7 Max ultrasound machines to v5.10.0. The Mindray TE5, TE7, and TE7 Max does not typically require internet a...",
            "products": [
              "Mindray TE5 >=5.0.0|<=5.9.0"
            ],
            "url": null
          }
        ],
        "ssvc": "SSVCv2/E:N/A:N/T:T/2026-11-24T14:50:10Z/",
        "summary": "The Mindray TE5, TE7, and TE7 Max includes a legacy insecure update mechanism. During startup, the TE5, TE7, TE7 Max automatically checks for and downloads a...",
        "title": "Mindray TE5, TE7, and TE7 Max Download of code without integrity check"
      }
    ],
    "vulnerability_count": 3
  },
  "observed_at_ms": 1797263126977,
  "source_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-344-01.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `advisory.id` | The unique CISA advisory identifier, formatted with an ICSA or ICSMA prefix. |
| `advisory.kind` | The category of the advisory, such as 'ics_medical' or 'ics'. |
| `advisory.products[].version` | The affected version or version comparison expression for the specific hardware or software product. |
| `advisory.sectors[]` | The critical infrastructure sectors associated with the affected product deployment, such as 'Healthcare and Public Health'. |
| `advisory.vulnerabilities[].cve` | The Common Vulnerabilities and Exposures (CVE) identifier assigned to the specific flaw. |
| `advisory.vulnerabilities[].cvss_v3.base_score` | The CVSS version 3.x base severity score, expressed as a float from 0.0 to 10.0. |
| `advisory.vulnerabilities[].remediations[].details` | The vendor remediation instructions, patch recommendations, or mitigation steps. |
| `advisory.vulnerabilities[].ssvc` | The Stakeholder-Specific Vulnerability Categorization decision string and timestamp. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the advisory data was fetched. |

### Notes

- Requests require either `advisory_id` (case-insensitive, matching the pattern `^\s*[Ii][Cc][Ss]([Aa]|[Mm][Aa])-[0-9]{2}-[0-9]{3}-[0-9]{2}[A-Za-z]?(-[0-9]{1,2})?\s*$`) or `url` pointing to a cisa.gov advisory page or raw CSAF JSON file.
- CVSS v2, v3, and v4 objects are populated conditionally depending on what scoring data CISA provided in the advisory source.
- To search across advisory records rather than fetching by a known identifier, use [cisa-kev/ics-search](/apis/cisa-kev/ics-search), or list the most recently published items with [cisa-kev/ics-latest](/apis/cisa-kev/ics-latest).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/ics-advisory.json`](../../../catalog/models/cisa-kev/ics-advisory.json) · Store page: https://www.sandbase.ai/model/cisa-kev/ics-advisory
