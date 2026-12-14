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

One CISA ICS (ICSA) or ICS medical (ICSMA) advisory by id or cisa.gov advisory URL, normalised from CISA's CSAF 2.0 document: title, vendor, every affected product with version or range, each CVE with CWE, CVSS v3 (v4 and v2 where CISA gives them), SSVC, affected/fixed product lists and remediations (vendor fixes, mitigations, workarounds), critical infrastructure sectors, countries deployed, vendor headquarters, CISA's recommended practices, acknowledgements and revision history. CISA coordinates disclosure for OT and medical vendors (Siemens, Rockwell, Schneider Electric, Hitachi Energy, Baxter and others) whose products NVD CPEs and OSV package ecosystems match poorly; these advisories add the vendor's own product and firmware version ranges, critical infrastructure sectors, deployment countries and CISA's mitigations.

### When to use

You have an ICSA-/ICSMA- id (ICSA-24-284-20) or a cisa.gov/news-events/ics-advisories or ics-medical-advisories URL and need affected OT or medical device versions, fixes and mitigations. For a CVE's NVD record use nvd-nist-gov; for open-source package vulnerabilities use osv-dev.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/ics-advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | No | ICSA-24-284-20 or ICSMA-24-249-01 (case-insensitive). Give advisory_id or url. Pattern: ^\s*[Ii][Cc][Ss]([Aa]/[Mm][Aa])-[0-9]{2}-[0-9]{3}-[0-9]{2}[A-Za-z]?(-[0-9]{1,2})?\s*$. |
| `url` | string | No | A cisa.gov ICS or ICS medical advisory page, e.g. https://www.cisa.gov/news-events/ics-advisories/icsa-24-284-20, or a cisagov/CSAF file URL on github.com or raw.githubusercontent.com. Pattern: ^https?://. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory": {
    "acknowledgments": [
      {
        "names": [
          "Trevor Flynn"
        ],
        "organization": null,
        "summary": "reporting this vulnerability to CISA"
      }
    ],
    "advisory_url": "https://www.cisa.gov/news-events/ics-advisories/icsa-24-284-20",
    "countries": [
      "Worldwide"
    ],
    "csaf_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2024/icsa-24-284-20.json",
    "current_release_date": "2024-10-10T06:00:00.000000Z",
    "headquarters": "United States",
    "id": "ICSA-24-284-20",
    "initial_release_date": "2024-10-10T06:00:00.000000Z",
    "kind": "ics",
    "legal_notices": [
      {
        "text": "All information products included in https://us-cert.cisa.gov/ics are provided \"as is\" for informational purposes only. The Department of Homeland Security (...",
        "title": "Legal Notice"
      }
    ],
    "max_cvss_v3": {
      "base_score": 7.5,
      "severity": "HIGH"
    },
    "products": [
      {
        "family": null,
        "name": "Rockwell Automation ControlLogix 5580: <V33.017_V34.014_V35.013_V36.011",
        "product": "ControlLogix 5580",
        "product_id": "CSAFPID-0001",
        "vendor": "Rockwell Automation",
        "version": "<V33.017_V34.014_V35.013_V36.011",
        "version_kind": "range"
      }
    ],
    "prose_withheld": false,
    "recommended_practices": [
      "CISA recommends users take defensive measures to minimize the risk of exploitation of this vulnerability, such as:"
    ],
    "references": [
      {
        "summary": "Recommended Practices",
        "url": "https://www.cisa.gov/uscert/ics/alerts/ICS-ALERT-10-301-01"
      }
    ],
    "revision_history": [
      {
        "date": "2024-10-10T06:00:00.000000Z",
        "number": "1",
        "summary": "Initial Publication"
      }
    ],
    "risk_evaluation": "Successful exploitation of this vulnerability could allow an attacker to send a specially crafted CIP message and cause a denial-of-service condition on the ...",
    "sectors": [
      "Critical Manufacturing"
    ],
    "status": "final",
    "title": "Rockwell Automation ControlLogix",
    "tlp": "WHITE",
    "vendors": [
      "Rockwell Automation"
    ],
    "version": "1",
    "vulnerabilities": [
      {
        "cve": "CVE-2024-6207",
        "cvss_v2": null,
        "cvss_v3": {
          "base_score": 7.5,
          "severity": "HIGH",
          "vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H",
          "version": "3.1"
        },
        "cvss_v4": {
          "base_score": null,
          "severity": null,
          "vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N"
        },
        "cwe": {
          "id": "CWE-20",
          "name": "Improper Input Validation"
        },
        "fixed": [],
        "known_affected": [
          "Rockwell Automation ControlLogix 5580: <V33.017_V34.014_V35.013_V36.011"
        ],
        "known_not_affected": [],
        "references": [
          {
            "summary": "www.cve.org",
            "url": "https://www.cve.org/CVERecord?id=CVE-2024-6207"
          }
        ],
        "remediations": [
          {
            "category": "mitigation",
            "details": "Rockwell Automations recommends users update to V33.017, V34.014, V35.013, or V36.011.",
            "products": [
              "Rockwell Automation ControlLogix 5580: <V33.017_V34.014_V35.013_V36.011"
            ],
            "url": null
          }
        ],
        "ssvc": null,
        "summary": "A denial-of-service vulnerability exists in the affected products that will cause the device to result in a major nonrecoverable fault (MNRF) when it receive...",
        "title": null
      }
    ],
    "vulnerability_count": 1
  },
  "observed_at_ms": 1792790936868,
  "source_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2024/icsa-24-284-20.json"
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/ics-advisory.json`](../../../catalog/models/cisa-kev/ics-advisory.json) · Store page: https://www.sandbase.ai/model/cisa-kev/ics-advisory
