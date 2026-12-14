# CISA KEV Aa Latest API: pricing, parameters and code examples

`cisa-kev/aa-latest` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

What did CISA post this week or this month: the latest joint advisories or alerts, with their CVEs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/aa-latest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/aa-latest', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/aa-latest", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/aa-latest", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/aa-latest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string |  | Default cybersecurity_advisory.  |
| `limit` | number |  | Default 5.  |

## Details

The newest CISA cybersecurity advisories (AA-, from the advisories RSS feed, about the last 10) or alerts (the alerts feed, about the last 30) with alert code, title, URL, publication time in UTC, executive summary, CVEs, CWEs, ATT&CK technique ids and STIX indicator links read from each item's full text. Not ICS advisories: ICSA-/ICSMA- ids are ics_advisory. What it adds over nvd-nist-gov, osv-dev and KEV: the threat context (actors, TTPs, IOCs, mitigations) CISA and its partners post about exploitation, not vulnerability records.

### When to use

What did CISA post this week or this month: the latest joint advisories or alerts, with their CVEs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/aa-latest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kind` | string | No | Default cybersecurity_advisory. |
| `limit` | number | No | Default 5. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "kind": "cybersecurity_advisory",
  "observed_at_ms": 1797196869611,
  "results": [
    {
      "cves": [
        "CVE-2020-3259"
      ],
      "cwes": [
        "CWE-288"
      ],
      "id": "AA26-293A",
      "kind": "cybersecurity_advisory",
      "mitre_attack_techniques": [
        "T1110"
      ],
      "published": "2026-10-19T19:18:07Z",
      "stix_files": [
        {
          "format": "xml",
          "url": "https://www.cisa.gov/sites/default/files/2026-10/AA26-293A-stix.xml"
        }
      ],
      "summary": "This advisory details recent activity by the SafePay ransomware group. SafePay actors have been highly active since August 2024, targeting businesses and cri...",
      "title": "#StopRansomware: SafePay Ransomware",
      "url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a"
    }
  ],
  "source_url": "https://www.cisa.gov/cybersecurity-advisories/cybersecurity-advisories.xml"
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/aa-latest.json`](../../../catalog/models/cisa-kev/aa-latest.json) · Store page: https://www.sandbase.ai/model/cisa-kev/aa-latest
