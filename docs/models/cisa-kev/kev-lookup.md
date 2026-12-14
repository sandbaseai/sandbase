# CISA KEV Lookup API: pricing, parameters and code examples

`cisa-kev/kev-lookup` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have CVE ids and need to know whether they are known exploited, whether ransomware uses them, and what CISA requires and by when.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/kev-lookup", "cve_ids": ["CVE-2026-140097"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/kev-lookup', {'cve_ids': ['CVE-2026-140097']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/kev-lookup", {
  "cve_ids": [
    "CVE-2026-140097"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/kev-lookup", sandbase.Params{
	"cve_ids": []any{"CVE-2026-140097"},
})
```

Same call via the path form: `POST /v1/api/cisa-kev/kev-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cve_ids` | array | yes | CVE ids, e.g. CVE-2021-44228 (case-insensitive; duplicates are answered once).  |

## Details

The CISA KEV Lookup API checks a batch of CVE IDs against CISA's Known Exploited Vulnerabilities catalog. It accepts an array of CVE strings and returns exploitation status along with full catalog entries, including remediation deadlines, known ransomware links, and vendor notes. It also provides catalog metadata such as current version and release timestamps.

### Use cases

- Verify whether newly identified CVEs in your environment are listed as actively exploited by CISA.
- Extract mandatory federal due dates and required remediation actions for compliance reporting.
- Assess whether specific vulnerabilities are linked to active ransomware campaigns.
- Retrieve vendor mitigation advisories and BOD 26-04 triage flags for prioritized patch management.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/kev-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cve_ids": ["CVE-2026-140097"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cve_ids` | array<string> | Yes | CVE ids, e.g. CVE-2021-44228 (case-insensitive; duplicates are answered once). |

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
  "in_kev_count": 1,
  "observed_at_ms": 1797263126116,
  "requested": 1,
  "results": [
    {
      "cve_id": "CVE-2026-140097",
      "entry": {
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
      },
      "in_kev": true
    }
  ],
  "source_url": "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `catalog.catalog_version` | The version string of the CISA KEV catalog release, formatted as YYYY.MM.DD. |
| `catalog.count` | Total number of vulnerabilities currently cataloged in the CISA KEV database. |
| `in_kev_count` | The number of CVE IDs from the request that were found in the KEV catalog. |
| `results[].cve_id` | The CVE identifier queried in the request. |
| `results[].in_kev` | Boolean flag indicating whether the vulnerability is present in the CISA KEV catalog. |
| `results[].entry.due_date` | The deadline for federal agencies to apply mitigations, in YYYY-MM-DD format. |
| `results[].entry.known_ransomware_campaign_use` | Indicates whether the vulnerability is known to be leveraged in ransomware campaigns (e.g., 'Known' or 'Unknown'). |
| `results[].entry.forensic_triage` | Status flag indicating whether the vulnerability requires forensic triage under BOD 26-04. |
| `results[].entry.note_urls` | List of URLs linking to vendor security advisories and CISA implementation directives. |
| `results[].entry.cwes` | List of Common Weakness Enumeration identifiers associated with the vulnerability. |

### Notes

- Accepts up to 100 CVE IDs per request in the `cve_ids` array; inputs are case-insensitive and duplicate entries are evaluated once.
- When a queried CVE is not listed in KEV, `in_kev` returns `false` and the `entry` field is omitted or null.
- To look up newly published entries across the entire catalog rather than specific CVEs, use [cisa-kev/kev-recent](/apis/cisa-kev/kev-recent) or search with [cisa-kev/kev-search](/apis/cisa-kev/kev-search).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/kev-lookup.json`](../../../catalog/models/cisa-kev/kev-lookup.json) · Store page: https://www.sandbase.ai/model/cisa-kev/kev-lookup
