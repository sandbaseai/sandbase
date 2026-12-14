# CISA KEV Search API: pricing, parameters and code examples

`cisa-kev/kev-search` · data API · CISA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You want every known exploited vulnerability for a vendor or product, those used by ransomware, those added or due in a date range, or the catalog page a user pasted.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cisa-kev/kev-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cisa-kev/kev-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cisa-kev/kev-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cisa-kev/kev-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cisa-kev/kev-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cwe` | string |  | CWE id, CWE-79 or 79. Pattern: ^\s*([Cc][Ww][Ee]-)?[0-9]{1,6}\s*$.  |
| `url` | string |  | A pasted cisa.gov KEV catalog page, print page, /kev or feed URL; its search_api_fulltext and field_cve values join query. Pattern: ^https?://.  |
| `query` | string |  | Words that must all appear (case-insensitive) in the CVE id, vendor, product, vulnerability name or description: 'Roundcube', 'remote code execution', 'CVE-2024'.  |
| `cursor` | string |  | next_cursor from a previous page of the same search.  |
| `due_to` | string |  | Latest federal due date, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$.  |
| `vendor` | string |  | Case-insensitive substring of the vendor or project: Ivanti, Microsoft, Apache.  |
| `product` | string |  | Case-insensitive substring of the product: Connect Secure, Exchange Server, Log4j.  |
| `added_to` | string |  | Latest date added, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$.  |
| `due_from` | string |  | Earliest federal due date, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$.  |
| `page_size` | number |  | Page size.  |
| `added_from` | string |  | Earliest date added, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$.  |
| `forensic_triage` | string |  | Yes keeps only CVEs that need forensic triage under BOD 26-04.  |
| `known_ransomware_campaign_use` | string |  | Known keeps only CVEs CISA confirms are used in ransomware campaigns.  |

## Details

This API queries and filters CISA's Known Exploited Vulnerabilities (KEV) catalog, returning structured vulnerability records ordered newest first. It accepts optional filters including vendor, product, CWE, full-text queries, BOD 26-04 forensic triage requirements, ransomware campaign usage, date ranges, or full cisa.gov catalog URLs.

### Use cases

- List all known exploited vulnerabilities affecting a specific vendor or software product.
- Identify vulnerabilities confirmed by CISA to be used in active ransomware campaigns.
- Filter for vulnerabilities requiring forensic triage under federal directive BOD 26-04.
- Track newly added catalog entries within a specific date range or remediation deadline window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cisa-kev/kev-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `added_from` | string | No | Earliest date added, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$. |
| `added_to` | string | No | Latest date added, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$. |
| `cursor` | string | No | next_cursor from a previous page of the same search. |
| `cwe` | string | No | CWE id, CWE-79 or 79. Pattern: ^\s*([Cc][Ww][Ee]-)?[0-9]{1,6}\s*$. |
| `due_from` | string | No | Earliest federal due date, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$. |
| `due_to` | string | No | Latest federal due date, YYYY-MM-DD, inclusive. Pattern: ^\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*$. |
| `forensic_triage` | string | No | Yes keeps only CVEs that need forensic triage under BOD 26-04. |
| `known_ransomware_campaign_use` | string | No | Known keeps only CVEs CISA confirms are used in ransomware campaigns. |
| `page_size` | number | No | Page size. |
| `product` | string | No | Case-insensitive substring of the product: Connect Secure, Exchange Server, Log4j. |
| `query` | string | No | Words that must all appear (case-insensitive) in the CVE id, vendor, product, vulnerability name or description: 'Roundcube', 'remote code execution', 'CVE-2024'. |
| `url` | string | No | A pasted cisa.gov KEV catalog page, print page, /kev or feed URL; its search_api_fulltext and field_cve values join query. Pattern: ^https?://. |
| `vendor` | string | No | Case-insensitive substring of the vendor or project: Ivanti, Microsoft, Apache. |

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
  "next_cursor": "2026-11-25.CVE-2026-133311",
  "observed_at_ms": 1797196872325,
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
  "total_matches": 1826
}
```

### Response fields

| Field | Meaning |
|---|---|
| `catalog.catalog_version` | The version identifier assigned to the KEV catalog release, formatted as YYYY.MM.DD. |
| `catalog.count` | The total number of vulnerabilities published in the upstream CISA catalog. |
| `total_matches` | The total number of vulnerability entries matching the submitted search criteria. |
| `next_cursor` | An opaque pagination cursor to retrieve the next page of results, or null when on the last page. |
| `results[].cve_id` | The standard CVE identifier for the vulnerability. |
| `results[].cwes[]` | Common Weakness Enumeration identifiers associated with the vulnerability, such as CWE-116. |
| `results[].date_added` | The date CISA added the vulnerability to the KEV catalog, formatted as YYYY-MM-DD. |
| `results[].due_date` | The federal action deadline date for remediating the vulnerability, formatted as YYYY-MM-DD. |
| `results[].forensic_triage` | Indicates whether the entry mandates forensic triage under BOD 26-04 ('Yes' or 'No'). |
| `results[].known_ransomware_campaign_use` | CISA's confirmation status regarding ransomware campaign use ('Known' or 'Unknown'). |

### Notes

- Date parameters (`added_from`, `added_to`, `due_from`, `due_to`) require the `YYYY-MM-DD` format.
- Pagination is controlled using `page_size` and passing the returned `next_cursor` into subsequent requests.
- Pasting a full `cisa.gov` search or catalog URL into the `url` parameter automatically extracts and applies its embedded search criteria.
- To quickly inspect a single vulnerability by CVE identifier, use [cisa-kev/kev-lookup](/apis/cisa-kev/kev-lookup).
- Data comes from CISA KEV and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cisa-kev/kev-search.json`](../../../catalog/models/cisa-kev/kev-search.json) · Store page: https://www.sandbase.ai/model/cisa-kev/kev-search
