# CISA KEV Recent API: pricing, parameters and code examples

`cisa-kev/kev-recent` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need what CISA added to KEV today, this week or this month, or to answer a 'CISA adds N known exploited vulnerabilities' alert.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/kev-recent"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/kev-recent', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/kev-recent", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/kev-recent", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/kev-recent` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | number |  | Window length in days, ending today on CISA's US Eastern calendar; 1 means added today. CISA adds entries most weekdays, not every day.  |
| `cursor` | string |  | next_cursor from a previous page; it keeps that page's window.  |
| `page_size` | number |  | Page size.  |

## Details

CVEs CISA added to its Known Exploited Vulnerabilities (KEV) catalog in the last N days (default 7, 1 for today), read live from CISA's feed, newest first, with each full KEV entry (ransomware use, forensic triage, due date, required action, notes) and the catalog version, release time and count. What it adds over nvd-nist-gov and osv-dev: NVD's KEV fields appear only after NVD syncs, so new additions are missing or partial there for hours to days, and neither NVD nor OSV can list what CISA added on a given day.

### When to use

You need what CISA added to KEV today, this week or this month, or to answer a 'CISA adds N known exploited vulnerabilities' alert.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/kev-recent" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from a previous page; it keeps that page's window. |
| `days` | number | No | Window length in days, ending today on CISA's US Eastern calendar; 1 means added today. CISA adds entries most weekdays, not every day. |
| `page_size` | number | No | Page size. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "catalog": {
    "catalog_version": "2026.12.11",
    "count": 1826,
    "date_released": "2026-12-11T20:18:40.5654Z",
    "title": "CISA Catalog of Known Exploited Vulnerabilities"
  },
  "next_cursor": null,
  "observed_at_ms": 1797196872331,
  "results": [
    {
      "cve_id": "CVE-2026-140097",
      "cwes": [
        "CWE-116"
      ],
      "date_added": "2026-12-11",
      "due_date": "2026-12-14",
      "forensic_triage": "Yes",
      "known_ransomware_campaign_use": "Unknown",
      "note_urls": [
        "https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7"
      ],
      "notes": "This vulnerability could affect an open-source component, third-party library, protocol, or proprietary implementation that could be used by different produc...",
      "product": "Vite",
      "required_action": "Apply mitigations in accordance with vendor instructions, ensuring compliance with CISA’s BOD 26-04 Prioritizing Security Updates Based on Risk (see URL in N...",
      "short_description": "Vite contains an improper encoding or escaping of output vulnerability that allows an unauthenticated remote attacker to inject code through crafted module i...",
      "vendor_project": "Vite",
      "vulnerability_name": "Vite Improper Encoding or Escaping of Output Vulnerability"
    }
  ],
  "source_url": "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
  "total_matches": 12,
  "window": {
    "days": 7,
    "from": "2026-12-07",
    "to": "2026-12-13"
  }
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/kev-recent.json`](../../../catalog/models/cisa-kev/kev-recent.json) · Store page: https://www.sandbase.ai/model/cisa-kev/kev-recent
