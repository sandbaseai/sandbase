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
  -d '{"model": "cisa-kev/kev-lookup", "cve_ids": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/kev-lookup', {'cve_ids': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/kev-lookup", {
  "cve_ids": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/kev-lookup", sandbase.Params{
	"cve_ids": []any{"[]"},
})
```

Same call via the path form: `POST /v1/api/cisa-kev/kev-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cve_ids` | array | yes | CVE ids, e.g. CVE-2021-44228 (case-insensitive; duplicates are answered once).  |

## Details

Check up to 100 CVE ids against CISA's Known Exploited Vulnerabilities (KEV) catalog, read live from CISA's feed: for each id, in_kev and the full KEV entry (vendor and product, vulnerability name, date added, federal due date and required action, known ransomware campaign use, BOD 26-04 forensic triage flag, CISA's notes with vendor advisory links, CWEs), plus the catalog version and release time. What it adds over nvd-nist-gov and osv-dev: NVD carries only an in_kev flag with date added, due date and required action, and lags CISA by hours to days; it has no ransomware use, forensic triage, notes or catalog version. OSV has no KEV data.

### When to use

You have CVE ids and need to know whether they are known exploited, whether ransomware uses them, and what CISA requires and by when.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/kev-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cve_ids": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cve_ids` | array<string> | Yes | CVE ids, e.g. CVE-2021-44228 (case-insensitive; duplicates are answered once). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "catalog": {
    "catalog_version": "2026.10.23",
    "count": 1756,
    "date_released": "2026-10-23T19:30:18.9209Z",
    "title": "CISA Catalog of Known Exploited Vulnerabilities"
  },
  "in_kev_count": 1,
  "observed_at_ms": 1792790027238,
  "requested": 1,
  "results": [
    {
      "cve_id": "CVE-2021-44228",
      "entry": {
        "cve_id": "CVE-2021-44228",
        "cwes": [
          "CWE-20"
        ],
        "date_added": "2021-12-10",
        "due_date": "2021-12-24",
        "forensic_triage": "No",
        "known_ransomware_campaign_use": "Known",
        "note_urls": [
          "https://nvd.nist.gov/vuln/detail/CVE-2021-44228"
        ],
        "notes": "https://nvd.nist.gov/vuln/detail/CVE-2021-44228",
        "product": "Log4j2",
        "required_action": "For all affected software assets for which updates exist, the only acceptable remediation actions are: 1) Apply updates; OR 2) remove affected assets from ag...",
        "short_description": "Apache Log4j2 contains a vulnerability where JNDI features do not protect against attacker-controlled JNDI-related endpoints, allowing for remote code execut...",
        "vendor_project": "Apache",
        "vulnerability_name": "Apache Log4j2 Remote Code Execution Vulnerability"
      },
      "in_kev": true
    }
  ],
  "source_url": "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
}
```

### Notes

- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/kev-lookup.json`](../../../catalog/models/cisa-kev/kev-lookup.json) · Store page: https://www.sandbase.ai/model/cisa-kev/kev-lookup
