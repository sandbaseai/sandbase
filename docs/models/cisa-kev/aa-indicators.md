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

This API extracts structured threat indicators, malware names, MITRE ATT&CK techniques, and CVEs from the STIX 2.1 bundle associated with a CISA cybersecurity advisory. It accepts either an advisory alert code (such as AA26-293A) or a direct CISA advisory webpage URL.

### Use cases

- Ingesting IP addresses and file hashes into SIEM or perimeter blocklists for threat detection.
- Mapping adversary techniques from CISA advisories to organizational security controls via MITRE ATT&CK IDs.
- Enriching threat intelligence platform (TIP) feeds with verified campaign malware and vulnerability references.
- Correlating CISA-reported exploitation campaigns against internal asset telemetry using CVE IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/aa-indicators" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"advisory_id": "AA26-293A"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advisory_id` | string | No | Alert code of a cybersecurity advisory, e.g. AA26-293A (case-insensitive). Pattern: ^\s*[Aa][Aa][0-9]{2}-[0-9]{3}[A-Za-z]\s*$. |
| `url` | string | No | A pasted cisa.gov page: /news-events/cybersecurity-advisories/aa26-293a, /news-events/alerts/2026/10/21/<slug>, /news-events/analysis-reports/<slug>, or a legacy us-cert /ncas/alerts/aa20-352a path. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory_id": "AA26-293A",
  "observed_at_ms": 1797263124689,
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

### Response fields

| Field | Meaning |
|---|---|
| `advisory_id` | The CISA alert identifier for the advisory, formatted as AA followed by two-digit year, hyphen, three-digit sequence, and an alphabetic suffix. |
| `observed_at_ms` | Timestamp when the advisory indicators were retrieved and parsed, in milliseconds since Unix epoch. |
| `stix.indicator_count` | Total count of individual indicators of compromise contained in the parsed STIX bundle. |
| `stix.indicators[].type` | The indicator type derived from the STIX object, such as ipv4-addr or file-hash-sha256. |
| `stix.indicators[].value` | The observable value, such as an IP address string or a cryptographic file hash. |
| `stix.indicators[].pattern` | The formal STIX 2.1 pattern expression defining the observable match criteria. |
| `stix.attack_patterns[].id` | The MITRE ATT&CK technique or sub-technique identifier, such as T1486 or T1569.002. |
| `stix.malware[]` | Names of malware strains, ransomware variants, or utilities identified in the threat report. |
| `stix.vulnerabilities[]` | CVE identifiers associated with the exploitation activity described in the report. |
| `stix_files[].format` | The file format of an available upstream CISA indicator file, such as json or xml. |

### Notes

- The stix object is null when an advisory only provides legacy STIX 1 XML files or contains no indicator bundle.
- Advisory codes must match the AA alert pattern (for example, AA26-293A); for Industrial Control Systems alerts with ICSA or ICSMA prefixes, use [cisa-kev/ics-advisory](/apis/cisa-kev/ics-advisory).
- To retrieve general advisory text and summaries rather than parsed STIX indicators, use [cisa-kev/aa-advisory](/apis/cisa-kev/aa-advisory).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/aa-indicators.json`](../../../catalog/models/cisa-kev/aa-indicators.json) · Store page: https://www.sandbase.ai/model/cisa-kev/aa-indicators
