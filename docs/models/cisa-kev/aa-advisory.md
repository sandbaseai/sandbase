# CISA KEV Aa Advisory API: pricing, parameters and code examples

`cisa-kev/aa-advisory` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an AA- alert code or a cisa.gov advisory or alert URL and need what CISA says: who is behind it, which CVEs and techniques, what to do.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/aa-advisory"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/aa-advisory', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/aa-advisory", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/aa-advisory", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/aa-advisory` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted cisa.gov page: /news-events/cybersecurity-advisories/aa26-293a, /news-events/alerts/2026/10/21/<slug>, /news-events/analysis-reports/<slug>, or a legacy us-cert /ncas/alerts/aa20-352a path.  |
| `text_chars` | number |  | Body text characters to return, default 20,000; 0 returns no text.  |
| `advisory_id` | string |  | Alert code of a cybersecurity advisory, e.g. AA26-293A (case-insensitive). Pattern: ^\s*[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]\s*$.  |

## Details

This API retrieves details for a single CISA cybersecurity advisory, alert, or analysis report using an AA alert code or a CISA URL. It returns structured threat context including referenced CVEs, CWEs, MITRE ATT&CK techniques, executive summaries, full text, and links to STIX data and PDF files. Use this endpoint when you need operational threat context, threat actor behaviors, and recommended mitigations beyond raw vulnerability data.

### Use cases

- Enrich internal threat intelligence feeds with CISA actor attributions, TTPs, and IOC download links.
- Map observed CVEs in your environment to specific MITRE ATT&CK technique IDs cited in joint advisories.
- Automate the ingestion of CISA STIX bundle URLs into threat detection and SIEM platforms.
- Extract executive summaries and mitigation guidance for incident response reporting during active campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/aa-advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"advisory_id": "AA26-293A"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | No | Alert code of a cybersecurity advisory, e.g. AA26-293A (case-insensitive). Pattern: ^\s*[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]\s*$. |
| `text_chars` | number | No | Body text characters to return, default 20,000; 0 returns no text. |
| `url` | string | No | A pasted cisa.gov page: /news-events/cybersecurity-advisories/aa26-293a, /news-events/alerts/2026/10/21/<slug>, /news-events/analysis-reports/<slug>, or a legacy us-cert /ncas/alerts/aa20-352a path. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory": {
    "cves": [
      "CVE-2020-3259"
    ],
    "cwes": [
      "CWE-288"
    ],
    "headings": [
      "Advisory at a Glance"
    ],
    "id": "AA26-293A",
    "kind": "cybersecurity_advisory",
    "last_revised": null,
    "mitre_attack_techniques": [
      "T1110"
    ],
    "pdf_urls": [
      "https://www.cisa.gov/sites/default/files/2026-10/aa26-293a-stopransomware-safepay-ransomware-508c_0.pdf"
    ],
    "release_date": "2026-10-20",
    "revisions": [
      "October 20, 2026: Initial version."
    ],
    "stix_files": [
      {
        "format": "xml",
        "url": "https://www.cisa.gov/sites/default/files/2026-10/AA26-293A-stix.xml"
      }
    ],
    "summary": "This advisory details recent activity by the SafePay ransomware group. SafePay actors have been highly active since August 2024, targeting businesses and cri...",
    "text": "Advisory at a Glance\nThis advisory details recent activity by the SafePay ransomware group. SafePay actors have been highly active since August 2024, targeti...",
    "text_truncated": true,
    "title": "#StopRansomware: SafePay Ransomware",
    "topics": [
      "Cyber Threats and Response"
    ],
    "url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a"
  },
  "observed_at_ms": 1797263123365,
  "source_url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `advisory.id` | The unique advisory identifier string, formatted as an AA alert code (e.g., AA26-293A). |
| `advisory.title` | The official publication title of the advisory or alert. |
| `advisory.cves[]` | List of standard CVE vulnerability identifiers referenced within the advisory text. |
| `advisory.mitre_attack_techniques[]` | List of MITRE ATT&CK technique IDs identified in the threat actor's tactics, techniques, and procedures. |
| `advisory.stix_files[].url` | Direct download URL for the advisory's machine-readable STIX file in JSON or XML format. |
| `advisory.text` | The raw body text of the advisory, truncated according to the requested text_chars limit. |
| `advisory.text_truncated` | Boolean flag indicating whether the returned body text was truncated by the text_chars parameter. |
| `advisory.release_date` | The original publication date in YYYY-MM-DD format. |
| `observed_at_ms` | Unix millisecond timestamp recording when the advisory data was fetched. |

### Notes

- Queries accept either an advisory_id matching pattern `^[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]$` or a valid CISA webpage URL via the url parameter.
- The text_chars parameter controls the length of advisory.text (defaults to 20,000 characters; set to 0 to omit body text).
- This endpoint covers AA- advisories, alerts, and analysis reports; for industrial control systems advisories starting with ICSA- or ICSMA-, use [cisa-kev/ics-advisory](/apis/cisa-kev/ics-advisory).
- To discover alert IDs for recent publications before requesting full details, use [cisa-kev/aa-latest](/apis/cisa-kev/aa-latest).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/aa-advisory.json`](../../../catalog/models/cisa-kev/aa-advisory.json) · Store page: https://www.sandbase.ai/model/cisa-kev/aa-advisory
