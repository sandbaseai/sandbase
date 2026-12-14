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

One CISA cybersecurity advisory (AA- joint advisory: nation-state actors, #StopRansomware, cross-sector threats), alert or analysis report from its www.cisa.gov page, by alert code (AA26-293A) or pasted URL: title, release and last revised dates, topics, executive summary, CVEs, CWEs and MITRE ATT&CK technique ids mentioned, STIX indicator download links, PDF links, section headings, revision history and the body text. Not ICS advisories: ICSA-/ICSMA- ids are ics_advisory. What it adds over nvd-nist-gov, osv-dev and KEV: the threat context (actors, TTPs, IOCs, mitigations) CISA and its partners post about exploitation, not vulnerability records.

### When to use

You have an AA- alert code or a cisa.gov advisory or alert URL and need what CISA says: who is behind it, which CVEs and techniques, what to do.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/aa-advisory" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | No | Alert code of a cybersecurity advisory, e.g. AA26-293A (case-insensitive). Pattern: ^\s*[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]\s*$. |
| `text_chars` | number | No | Body text characters to return, default 20,000; 0 returns no text. |
| `url` | string | No | A pasted cisa.gov page: /news-events/cybersecurity-advisories/aa26-293a, /news-events/alerts/2026/10/21/<slug>, /news-events/analysis-reports/<slug>, or a legacy us-cert /ncas/alerts/aa20-352a path. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory": {
    "cves": [],
    "cwes": [],
    "headings": [
      "Summary"
    ],
    "id": "AA20-352A",
    "kind": "cybersecurity_advisory",
    "last_revised": "2021-04-15",
    "mitre_attack_techniques": [
      "T1101.001"
    ],
    "pdf_urls": [
      "https://media.defense.gov/2020/Dec/17/2002554125/-1/-1/0/AUTHENTICATION_MECHANISMS_CSA_U_OO_198854_20.PDF"
    ],
    "release_date": null,
    "revisions": [
      "Initial version: December 17, 2020"
    ],
    "stix_files": [
      {
        "format": "xml",
        "url": "https://www.cisa.gov/sites/default/files/publications/AA20-352A.stix.xml"
      }
    ],
    "summary": "Updated April 15, 2021: The U.S. Government attributes this activity to the Russian Foreign Intelligence Service (SVR). Additional information may be found i...",
    "text": "Summary\nUpdated April 15, 2021: The U.S. Government attributes this activity to the Russian Foreign Intelligence Service (SVR). Additional information may be...",
    "text_truncated": true,
    "title": "Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations",
    "topics": [],
    "url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a"
  },
  "observed_at_ms": 1793205779938,
  "source_url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a"
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/aa-advisory.json`](../../../catalog/models/cisa-kev/aa-advisory.json) · Store page: https://www.sandbase.ai/model/cisa-kev/aa-advisory
