# SEC EDGAR Search API: pricing, parameters and code examples

`sec-edgar/search` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Primary-source deal terms across companies: licensing, collaboration, merger and acquisition agreements as filed, with upfront, milestone, royalty and per-share values.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Latest filing date. Alone, the range starts on 2001-01-01, the first day full-text search covers. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `from` | string |  | Earliest filing date. Alone, the range runs to today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `page` | number |  | Page.  |
| `forms` | array |  | Forms.  |
| `query` | string |  | Full-text query; wrap phrases in double quotes.  |
| `snippets` | object |  | Fetch the matched document of the first hits and return the sentences containing the query. Needs `query`. Off when omitted; the search output is then unchanged.  |

## Details

This endpoint executes full-text searches across SEC EDGAR filings submitted since 2001. It accepts text queries, filer Central Index Keys (CIK), form types, and filing date ranges. Responses return metadata for up to 100 matching filings per page alongside links to source documents and filing directories.

### Use cases

- Locate Item 1.01 material definitive agreements across 8-K filings to benchmark transaction terms and milestones.
- Search Form 8-K exhibits for phrases like "merger agreement" or "license agreement" within specific filing date windows.
- Filter filings for a single company using its CIK to track historical disclosures such as Form 4 insider reports.
- Identify Form 8-K Item 2.02 earnings releases across companies within a quarterly window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `forms` | array<string> | No | Forms. |
| `from` | string | No | Earliest filing date. Alone, the range runs to today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `page` | number | No | Page. |
| `query` | string | No | Full-text query; wrap phrases in double quotes. |
| `snippets` | object | No | Fetch the matched document of the first hits and return the sentences containing the query. Needs `query`. Off when omitted; the search output is then unchanged. |
| `to` | string | No | Latest filing date. Alone, the range starts on 2001-01-01, the first day full-text search covers. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "has_more": true,
  "hits": [
    {
      "accession_number": "0001140361-26-047716",
      "business_locations": [
        ""
      ],
      "document": "form4.xml",
      "document_url": "https://www.sec.gov/Archives/edgar/data/1780525/000114036126047716/form4.xml",
      "file_description": "FORM 4",
      "file_numbers": [
        "001-36743"
      ],
      "file_type": "4",
      "filers": [
        {
          "cik": "0001780525",
          "display_name": "Newstead Jennifer  (CIK 0001780525)",
          "name": "Newstead Jennifer"
        }
      ],
      "filing_date": "2026-12-10",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1780525/000114036126047716/0001140361-26-047716-index.htm",
      "form": "4",
      "incorporation_states": [
        ""
      ],
      "items": [],
      "period_ending": "2026-12-08",
      "root_form": "4",
      "score": null,
      "sic_codes": [
        "3571"
      ],
      "source_url": "https://www.sec.gov/Archives/edgar/data/1780525/000114036126047716/0001140361-26-047716-index.htm"
    }
  ],
  "next_page": 2,
  "observed_at_ms": 1797128961613,
  "page": 1,
  "page_size": 100,
  "query": {
    "cik": "0000320193",
    "forms": [],
    "from": null,
    "page": 1,
    "query": null,
    "to": null
  },
  "source_url": "https://efts.sec.gov/LATEST/search-index?from=0&ciks=0000320193",
  "total": 2177,
  "total_relation": "eq"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | The total number of filings matching the search criteria across all pages. |
| `count` | The number of filing hit objects returned in the current page, up to 100. |
| `has_more` | Boolean indicator that is true if additional pages of search results exist. |
| `hits[].accession_number` | The SEC-assigned unique identifier for the filing in '0000000000-00-000000' format. |
| `hits[].form` | The submission form type of the filing, such as '4', '8-K', or '10-K'. |
| `hits[].filing_date` | The date the filing was officially accepted by the SEC, formatted as YYYY-MM-DD. |
| `hits[].filers[].cik` | The 10-digit Central Index Key identifier of an associated entity or individual filer. |
| `hits[].document_url` | The direct HTTPS URL to the primary filed document on the SEC website. |
| `hits[].items` | An array of 8-K disclosure item numbers reported in the filing, such as '1.01' or '2.02'. |

### Notes

- Dates passed to `from` and `to` must follow the `YYYY-MM-DD` pattern; `from` defaults to `2001-01-01` if omitted while setting `to`, and `to` defaults to the current date if omitted while setting `from`.
- Exact phrase queries in `query` must be wrapped in double quotes.
- Setting the `snippets` object triggers sentence-level query match extraction directly from the matched document, which the index does not return by default.
- To look up company identification numbers or browse all recent filings for a specific filer, use [sec-edgar/company](/apis/sec-edgar/company) or [sec-edgar/filings](/apis/sec-edgar/filings).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/search.json`](../../../catalog/models/sec-edgar/search.json) · Store page: https://www.sandbase.ai/model/sec-edgar/search
