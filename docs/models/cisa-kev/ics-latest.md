# CISA KEV Ics Latest API: pricing, parameters and code examples

`cisa-kev/ics-latest` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

What did CISA post or change for industrial control systems or medical devices this week?

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves the most recently published or updated CISA Industrial Control Systems (ICS) and medical device security advisories, sorted newest first. It provides vulnerability details including CVE IDs, affected vendors, product version ranges, CVSS scores, and critical infrastructure sectors. Users can optionally filter results by advisory category and control the number of returned records.

### Use cases

- Monitor recently released OT and ICS security advisories to detect new risks to manufacturing networks.
- Track emergency updates and version revisions for clinical healthcare equipment and medical software.
- Enrich internal asset management databases with vendor-specific firmware vulnerability ranges.
- Automate alerting pipelines for high-severity or critical CVSS advisories impacting specific infrastructure sectors.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "observed_at_ms": 1797196870942,
  "results": [
    {
      "advisory_url": "https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-344-01",
      "countries": [
        "Worldwide"
      ],
      "csaf_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-344-01.json",
      "current_release_date": "2026-12-10T06:00:00.000000Z",
      "cves": [
        "CVE-2026-130825"
      ],
      "id": "ICSMA-26-344-01",
      "initial_release_date": "2026-12-10T06:00:00.000000Z",
      "is_revision": false,
      "kind": "ics_medical",
      "max_cvss_v3": {
        "base_score": 7.5,
        "severity": "HIGH"
      },
      "products": [
        "Mindray TE7 Max <=5.9.0"
      ],
      "sectors": [
        "Healthcare and Public Health"
      ],
      "title": "Mindray TE5, TE7, TE7 Max Ultrasound Machines",
      "vendors": [
        "Mindray"
      ],
      "version": "1"
    }
  ],
  "source_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/changes.csv"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of advisory records returned in this response. |
| `observed_at_ms` | Unix millisecond timestamp indicating when the advisory change log was processed. |
| `results[].id` | The official CISA identifier for the advisory, such as ICSMA-26-344-01. |
| `results[].kind` | The advisory category, such as ics for industrial control systems or ics_medical for medical devices. |
| `results[].is_revision` | Boolean flag indicating whether the advisory is an updated revision rather than an initial publication. |
| `results[].current_release_date` | The ISO 8601 UTC timestamp when the advisory was most recently published or revised. |
| `results[].cves[]` | Standard CVE identifier assigned to the vulnerability tracked in the advisory. |
| `results[].products[]` | Affected hardware or software product name alongside its vulnerable version expression. |
| `results[].max_cvss_v3.base_score` | The highest CVSS v3 base score recorded across all vulnerabilities in the advisory, ranging from 0.0 to 10.0. |
| `results[].sectors[]` | Critical infrastructure sector associated with the affected systems, such as Healthcare and Public Health. |

### Notes

- The optional kind parameter accepts either ics (for ICSA advisories) or ics_medical (for ICSMA advisories) to restrict results.
- The limit parameter controls the maximum count of returned advisories in a single call.
- For historical lookups or date-bounded queries instead of the latest change feed, use [cisa-kev/ics-search](/apis/cisa-kev/ics-search).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/ics-latest.json`](../../../catalog/models/cisa-kev/ics-latest.json) · Store page: https://www.sandbase.ai/model/cisa-kev/ics-latest
