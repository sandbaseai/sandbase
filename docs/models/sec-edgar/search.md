# SEC EDGAR Search API: pricing, parameters and code examples

`sec-edgar/search` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Primary-source deal terms across companies: licensing, collaboration, merger and acquisition agreements as filed, with upfront, milestone, royalty and per-share values.

## Pricing

- **$0.01 per call** (USD)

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

EDGAR full-text search across every filer since 2001, including the 8-Ks and press-release exhibits that disclose licensing, collaboration and acquisition deals: filter by phrase, form types, filing-date range and CIK. Returns 100 hits per page with accession number, form, filer names and CIKs, 8-K item codes, period and direct document URLs. Use it for cross-company questions such as 8-K Item 1.01 license agreements or Item 2.02 results this quarter. Pass `snippets` to also fetch the matched document of the first hits and return the sentences containing the query (EDGAR's index returns no highlights itself).

### When to use

Primary-source deal terms across companies: licensing, collaboration, merger and acquisition agreements as filed, with upfront, milestone, royalty and per-share values. Search forms ["8-K"] for a quoted phrase such as "license agreement" or "merger agreement" over a from/to date range, keep hits whose items include 1.01 (material definitive agreement) or 2.01 (completed acquisition), and pass snippets to get the sentences that state the terms; an EX-99.1 hit is usually the company's press release. sic_codes 2834 and 2836 mark pharmaceutical and biotech filers. Also any other cross-company full-text question, such as 8-K Item 2.02 filings this quarter.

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

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/search.json`](../../../catalog/models/sec-edgar/search.json) · Store page: https://www.sandbase.ai/model/sec-edgar/search
