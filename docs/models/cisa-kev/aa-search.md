# CISA KEV Aa Search API: pricing, parameters and code examples

`cisa-kev/aa-search` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need the CISA advisories about an actor, malware, CVE, sector or period, or want to turn a filtered cisa.gov listing URL into data.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/aa-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/aa-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/aa-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/aa-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/aa-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted www.cisa.gov/news-events/cybersecurity-advisories listing URL; search_api_fulltext and f[] facet filters are applied, explicit inputs win.  |
| `kind` | string |  | Default cybersecurity_advisory (AA-); any includes alerts, analysis reports and other listing types.  |
| `limit` | number |  | Results per call, default 10.  |
| `query` | string |  | Words for cisa.gov's full-text search, e.g. Volt Typhoon, ransomware, CVE-2023-4966.  |
| `cursor` | string |  | next_cursor of a previous call.  |
| `sector` | string |  | A critical infrastructure sector as CISA tags it, e.g. Energy, Water and Wastewater Systems, Healthcare and Public Health (case-insensitive, a unique part suffices).  |
| `partner` | string |  | A co-sealer tag, e.g. Federal Bureau of Investigation, National Security Agency, Five Eyes, International.  |
| `published_to` | string |  | Latest release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `threat_actor` | string |  | China, Iran, North Korea or Russia (case-insensitive).  |
| `published_from` | string |  | Earliest release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API searches CISA's official cybersecurity advisories, alerts, and analysis reports, returning matching documents ordered from newest to oldest. It accepts full-text search terms such as threat actor names, CVEs, or malware, alongside filters for publication dates, nation-state actors, partner agencies, and industry sectors. Alternatively, it can parse and execute the search parameters contained in a standard cisa.gov advisories listing URL.

### Use cases

- Find all joint cybersecurity advisories co-authored by the FBI or NSA concerning specific ransomware strains.
- Track nation-state threat activity associated with China, Russia, Iran, or North Korea targeting critical infrastructure.
- Identify historical and recent CISA advisories mentioning specific CVE IDs to analyze documented in-the-wild exploitation.
- Convert a filtered advisory search URL from cisa.gov into structured JSON records for threat intelligence ingestion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/aa-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor of a previous call. |
| `kind` | string | No | Default cybersecurity_advisory (AA-); any includes alerts, analysis reports and other listing types. |
| `limit` | number | No | Results per call, default 10. |
| `partner` | string | No | A co-sealer tag, e.g. Federal Bureau of Investigation, National Security Agency, Five Eyes, International. |
| `published_from` | string | No | Earliest release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `published_to` | string | No | Latest release date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `query` | string | No | Words for cisa.gov's full-text search, e.g. Volt Typhoon, ransomware, CVE-2023-4966. |
| `sector` | string | No | A critical infrastructure sector as CISA tags it, e.g. Energy, Water and Wastewater Systems, Healthcare and Public Health (case-insensitive, a unique part suffices). |
| `threat_actor` | string | No | China, Iran, North Korea or Russia (case-insensitive). |
| `url` | string | No | A pasted www.cisa.gov/news-events/cybersecurity-advisories listing URL; search_api_fulltext and f[] facet filters are applied, explicit inputs win. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "index_pages_read": 1,
  "next_cursor": "0:163",
  "observed_at_ms": 1797196869611,
  "results": [
    {
      "id": "AA26-293A",
      "kind": "cybersecurity_advisory",
      "kind_label": "Cybersecurity Advisory",
      "mitre_attack_tactics": [
        "Initial Access (TA0001)"
      ],
      "partners": [
        "Federal Bureau of Investigation"
      ],
      "release_date": "2026-10-20",
      "sectors": [],
      "threat_actors": [],
      "title": "#StopRansomware: SafePay Ransomware",
      "url": "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a"
    }
  ],
  "source_url": "https://www.cisa.gov/index/advisories"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of advisory items returned in the current response page. |
| `next_cursor` | An opaque pagination token passed to the cursor parameter of subsequent requests to retrieve the next page of results. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the search query was executed against the index. |
| `results[].id` | The unique advisory identifier assigned by CISA, such as an AA-prefixed alert code. |
| `results[].kind` | The category key of the publication, defaulting to cybersecurity_advisory. |
| `results[].mitre_attack_tactics[]` | MITRE ATT&CK tactic categories mapped to the advisory, including name and tactic ID. |
| `results[].partners[]` | Agencies and international bodies that co-authored or co-sealed the advisory, such as the Federal Bureau of Investigation. |
| `results[].release_date` | The publication date of the advisory formatted as YYYY-MM-DD. |
| `results[].title` | The headline title of the advisory as published on cisa.gov. |
| `results[].url` | The canonical web URL pointing to the full advisory on cisa.gov. |

### Notes

- Pagination is cursor-based; provide the `next_cursor` string from a response into the `cursor` parameter to fetch subsequent pages.
- Dates passed to `published_from` and `published_to` must strictly follow the `YYYY-MM-DD` format.
- This endpoint focuses on cybersecurity advisories (`AA-`); for Industrial Control Systems advisories (`ICSA-` and `ICSMA-`), use [cisa-kev/ics-search](/apis/cisa-kev/ics-search), or retrieve full alert details with [cisa-kev/aa-advisory](/apis/cisa-kev/aa-advisory).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/aa-search.json`](../../../catalog/models/cisa-kev/aa-search.json) · Store page: https://www.sandbase.ai/model/cisa-kev/aa-search
