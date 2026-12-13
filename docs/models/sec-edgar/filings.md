# SEC EDGAR Filings API: pricing, parameters and code examples

`sec-edgar/filings` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and filing date.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/filings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/filings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/filings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/filings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/filings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `from` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `forms` | array |  | Form types to keep, exact match (case-insensitive). Empty keeps every form.  |
| `limit` | number |  | Limit.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `include_amendments` | boolean |  | Also keep /A amendments of the requested forms.  |

## Details

List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and filing date. Each record carries accession number, dates, 8-K item codes with captions, XBRL flags and direct document URLs. Reaches into older submission pages when `from` predates the recent window.

### When to use

List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and filing date. Each record carries accession number, dates, 8-K item codes with captions, XBRL flags and direct document URLs. Reaches into older submission pages when `from` predates the recent window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/filings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `forms` | array<string> | No | Form types to keep, exact match (case-insensitive). Empty keeps every form. |
| `from` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `include_amendments` | boolean | No | Also keep /A amendments of the requested forms. |
| `limit` | number | No | Limit. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |
| `to` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": {
    "cik": "0000320193",
    "name": "Apple Inc.",
    "tickers": [
      "AAPL"
    ]
  },
  "count": 25,
  "filings": [
    {
      "acceptance_datetime": "2026-12-10T23:30:25.000Z",
      "accession_number": "0001140361-26-047716",
      "act": null,
      "cik": "0000320193",
      "file_number": null,
      "filing_date": "2026-12-10",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
      "film_number": null,
      "form": "4",
      "is_inline_xbrl": false,
      "is_xbrl": false,
      "items": [],
      "primary_document": "xslF345X06/form4.xml",
      "primary_document_description": "FORM 4",
      "primary_document_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/xslF345X06/form4.xml",
      "report_date": "2026-12-08",
      "size_bytes": 4822,
      "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm"
    }
  ],
  "observed_at_ms": 1797128954221,
  "query": {
    "forms": [],
    "from": null,
    "include_amendments": false,
    "limit": 25,
    "to": null
  },
  "source_url": "https://data.sec.gov/submissions/CIK0000320193.json"
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/filings.json`](../../../catalog/models/sec-edgar/filings.json) · Store page: https://www.sandbase.ai/model/sec-edgar/filings
