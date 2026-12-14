# CISA KEV Ics Latest API: pricing, parameters and code examples

`cisa-kev/ics-latest` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

What did CISA post or change for industrial control systems or medical devices this week?

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/ics-latest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/ics-latest', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/ics-latest", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/ics-latest", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/ics-latest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string |  | Only ICSA (ics) or only ICSMA (ics_medical) advisories.  |
| `limit` | number |  | Limit.  |

## Details

The CISA ICS and ICS medical advisories most recently published or revised, newest first, from the CSAF repository's change log, each with vendors, product names with versions, CVEs, the highest CVSS v3 score, sectors, countries, whether it is a revision, and the cisa.gov and CSAF links. CISA coordinates disclosure for OT and medical vendors (Siemens, Rockwell, Schneider Electric, Hitachi Energy, Baxter and others) whose products NVD CPEs and OSV package ecosystems match poorly; these advisories add the vendor's own product and firmware version ranges, critical infrastructure sectors, deployment countries and CISA's mitigations.

### When to use

What did CISA post or change for industrial control systems or medical devices this week? Use ics_search with published_from for a fixed date range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/ics-latest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kind` | string | No | Only ICSA (ics) or only ICSMA (ics_medical) advisories. |
| `limit` | number | No | Limit. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "observed_at_ms": 1792790938392,
  "results": [
    {
      "advisory_url": "https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-295-01",
      "countries": [
        "Worldwide"
      ],
      "csaf_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-295-01.json",
      "current_release_date": "2026-10-22T06:00:00.000000Z",
      "cves": [
        "CVE-2026-111594"
      ],
      "id": "ICSMA-26-295-01",
      "initial_release_date": "2026-10-22T06:00:00.000000Z",
      "is_revision": false,
      "kind": "ics_medical",
      "max_cvss_v3": {
        "base_score": 8.1,
        "severity": "HIGH"
      },
      "products": [
        "InterSystems Corporation InterSystems IRIS for Health: 2026.2.0.221"
      ],
      "sectors": [
        "Healthcare and Public Health"
      ],
      "title": "InterSystems Corporation InterSystems IRIS for Health",
      "vendors": [
        "InterSystems Corporation"
      ],
      "version": "1"
    }
  ],
  "source_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/changes.csv"
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/ics-latest.json`](../../../catalog/models/cisa-kev/ics-latest.json) · Store page: https://www.sandbase.ai/model/cisa-kev/ics-latest
