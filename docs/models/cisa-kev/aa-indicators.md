# CISA KEV Aa Indicators API: pricing, parameters and code examples

`cisa-kev/aa-indicators` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need the IOCs (IPs, hashes, domains) or the malware and techniques of a CISA advisory for detection or enrichment.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/aa-indicators"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/aa-indicators', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/aa-indicators", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/aa-indicators", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/aa-indicators` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted cisa.gov page: /news-events/cybersecurity-advisories/aa26-293a, /news-events/alerts/2026/10/21/<slug>, /news-events/analysis-reports/<slug>, or a legacy us-cert /ncas/alerts/aa20-352a path.  |
| `advisory_id` | string |  | Alert code of a cybersecurity advisory, e.g. AA26-293A (case-insensitive). Pattern: ^\s*[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]\s*$.  |

## Details

Indicators of compromise of one CISA advisory from the STIX 2.1 JSON file CISA links from its page (by AA- alert code or URL): IP addresses, domains, URLs and file hashes with their STIX patterns, plus malware and tool names, ATT&CK attack patterns with technique ids and CVEs from the bundle. stix is null when the advisory links only a STIX 1 XML file or no indicators (stix_files lists what exists). Not ICS advisories: ICSA-/ICSMA- ids are ics_advisory. What it adds over nvd-nist-gov, osv-dev and KEV: the threat context (actors, TTPs, IOCs, mitigations) CISA and its partners post about exploitation, not vulnerability records.

### When to use

You need the IOCs (IPs, hashes, domains) or the malware and techniques of a CISA advisory for detection or enrichment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/aa-indicators" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | No | Alert code of a cybersecurity advisory, e.g. AA26-293A (case-insensitive). Pattern: ^\s*[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]\s*$. |
| `url` | string | No | A pasted cisa.gov page: /news-events/cybersecurity-advisories/aa26-293a, /news-events/alerts/2026/10/21/<slug>, /news-events/analysis-reports/<slug>, or a legacy us-cert /ncas/alerts/aa20-352a path. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory_id": "AA26-293A",
  "observed_at_ms": 1793205780155,
  "source_url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a",
  "stix": {
    "attack_patterns": [
      {
        "id": "T1486",
        "name": "Impact / Data Encrypted for Impact [T1486] (ENT)"
      }
    ],
    "indicator_count": 19,
    "indicators": [
      {
        "description": null,
        "name": null,
        "pattern": "[ipv4-addr:value = '77.37.49.40']",
        "type": "ipv4-addr",
        "valid_from": "2026-09-15T19:30:46.157Z",
        "value": "77.37.49.40"
      }
    ],
    "malware": [
      "WinRM"
    ],
    "report_name": "#StopRansomware: SafePay Ransomware",
    "report_published": "2026-10-15T00:00:00.000Z",
    "tools": [],
    "vulnerabilities": [
      "CVE-2024-40766"
    ]
  },
  "stix_files": [
    {
      "format": "xml",
      "url": "https://www.cisa.gov/sites/default/files/2026-10/AA26-293A-stix.xml"
    }
  ],
  "stix_json_url": "https://www.cisa.gov/sites/default/files/2026-10/AA26-293A-stix.json",
  "title": "#StopRansomware: SafePay Ransomware"
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/aa-indicators.json`](../../../catalog/models/cisa-kev/aa-indicators.json) · Store page: https://www.sandbase.ai/model/cisa-kev/aa-indicators
