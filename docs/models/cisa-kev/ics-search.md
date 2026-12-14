# CISA KEV Ics Search API: pricing, parameters and code examples

`cisa-kev/ics-search` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find CISA's advisories for an OT or medical vendor or product (Rockwell ControlLogix, Siemens SIMATIC, Baxter), for a CVE, for a sector, or for a date range.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/ics-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/ics-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/ics-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/ics-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/ics-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cve` | string |  | Only advisories listing this CVE. Reads candidate documents (advisories changed since January 1 of the CVE's year, those first released in the CVE's year first), up to 190 per call; follow next_cursor until a match or…  |
| `kind` | string |  | ics for ICSA advisories, ics_medical for ICSMA (medical device) advisories.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Words that must all appear in the advisory title (vendor and product), case-insensitive, e.g. ControlLogix or Siemens SIMATIC.  |
| `cursor` | string |  | next_cursor from the previous page, with the same filters. Pattern: ^[0-9]{1,6}$.  |
| `sector` | string |  | Critical infrastructure sector the advisory names, e.g. Energy, Healthcare and Public Health, Water and Wastewater Systems. Reads candidate documents, up to 190 per call; combine with a date range or vendor.  |
| `vendor` | string |  | Vendor name the title starts with, e.g. Rockwell Automation, Siemens, Schneider Electric.  |
| `published_to` | string |  | Latest initial release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `published_from` | string |  | Earliest initial release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API searches CISA Industrial Control Systems (ICS) and medical device security advisories released since 2010, ordered newest first. It filters records using parameters such as CVE identifiers, vendor names, title keywords, critical infrastructure sectors, advisory kinds, and publication date ranges. Each match includes core advisory identifiers, release timestamps, and source links to cisa.gov and CSAF JSON files.

### Use cases

- Monitor newly published security advisories for specific operational technology vendors like Siemens or Rockwell Automation.
- Track vulnerabilities and mitigation guidance affecting specific critical infrastructure sectors such as Energy or Healthcare.
- Locate official CISA ICS advisories associated with a known CVE identifier.
- Identify vulnerability notices for medical devices by filtering on the ics_medical advisory kind.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/ics-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page, with the same filters. Pattern: ^[0-9]{1,6}$. |
| `cve` | string | No | Only advisories listing this CVE. Reads candidate documents (advisories changed since January 1 of the CVE's year, those first released in the CVE's year first), up to 190 per call; follow next_cursor until a match or the end. Pattern: ^\s*[Cc][Vv][Ee]-[0-9]{4}-[0-9]{4,19}\s*$. |
| `kind` | string | No | ics for ICSA advisories, ics_medical for ICSMA (medical device) advisories. |
| `limit` | number | No | Limit. |
| `published_from` | string | No | Earliest initial release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `published_to` | string | No | Latest initial release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `query` | string | No | Words that must all appear in the advisory title (vendor and product), case-insensitive, e.g. ControlLogix or Siemens SIMATIC. |
| `sector` | string | No | Critical infrastructure sector the advisory names, e.g. Energy, Healthcare and Public Health, Water and Wastewater Systems. Reads candidate documents, up to 190 per call; combine with a date range or vendor. |
| `vendor` | string | No | Vendor name the title starts with, e.g. Rockwell Automation, Siemens, Schneider Electric. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "feed_updated": "2026-12-10T17:35:03.022991Z",
  "next_cursor": "20",
  "observed_at_ms": 1797196871207,
  "results": [
    {
      "advisory_url": "https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-344-01",
      "csaf_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsma-26-344-01.json",
      "current_release_date": "2026-12-10T06:00:00.000000Z",
      "id": "ICSMA-26-344-01",
      "initial_release_date": "2026-12-10T06:00:00.000000Z",
      "kind": "ics_medical",
      "title": "Mindray TE5, TE7, TE7 Max Ultrasound Machines"
    }
  ],
  "scanned": null,
  "source_url": "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/cisa-csaf-ot-feed-tlp-white.json",
  "total_candidates": 4036
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of advisory records returned in the current response page. |
| `next_cursor` | The pagination cursor string to provide in subsequent requests to retrieve the next set of results, or null if no more pages exist. |
| `total_candidates` | The total number of advisories evaluated in the underlying index. |
| `results[].id` | The official CISA advisory identifier, such as ICSA-26-344-06 or ICSMA-26-344-01. |
| `results[].title` | The advisory title, typically detailing the affected vendor and product line. |
| `results[].kind` | The classification of the advisory, either 'ics' for standard ICS alerts or 'ics_medical' for medical device advisories. |
| `results[].initial_release_date` | The ISO 8601 UTC timestamp indicating when the advisory was first published. |
| `results[].current_release_date` | The ISO 8601 UTC timestamp indicating the most recent update to the advisory. |
| `results[].advisory_url` | The URL to the human-readable advisory page hosted on cisa.gov. |
| `results[].csaf_url` | The direct URL to the machine-readable CSAF-formatted JSON file for the advisory. |

### Notes

- Use the 'cursor' parameter with the value returned in 'next_cursor' to paginate through results while maintaining identical filter parameters.
- Date filters ('published_from' and 'published_to') require strings formatted as 'YYYY-MM-DD'.
- Sector and CVE filters inspect up to 190 candidate records per request; clients must repeatedly follow 'next_cursor' until all matches are retrieved.
- To retrieve full vulnerability details, affected firmware versions, CVSS scores, and mitigation steps for a specific advisory ID, use [cisa-kev/ics-advisory](/apis/cisa-kev/ics-advisory).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/ics-search.json`](../../../catalog/models/cisa-kev/ics-search.json) · Store page: https://www.sandbase.ai/model/cisa-kev/ics-search
