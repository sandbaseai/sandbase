# SEC EDGAR Sections API: pricing, parameters and code examples

`sec-edgar/sections` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Item sections of a 10-K or 10-Q as plain text: Item 1 Business, 1A Risk Factors, 7 MD&A, 8 Financial Statements and so on (10-Q items carry their Part).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/sections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/sections', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/sections", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/sections", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/sections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `form` | string |  | Form.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `items` | array |  | Item ids to return, e.g. ["1A", "7"]. Default: all detected.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `max_chars` | number |  | Per-section text cap.  |
| `accession_number` | string |  | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This API extracts standard sections from SEC Form 10-K and 10-Q filings as plain text, such as Item 1 (Business) or Item 1A (Risk Factors). It requires a company identifier such as a CIK, ticker, filer name, or a specific filing accession number. By default, it retrieves the filer's most recent 10-K, but users can specify Form 10-Q or restrict the response to specific items.

### Use cases

- Extracting Item 1A (Risk Factors) to monitor disclosed operational and market risks over time.
- Pulling Item 7 (MD&A) text for automated sentiment analysis and executive commentary evaluation.
- Reviewing Item 1 (Business) descriptions to classify company operations and core product lines.
- Isolating specific quarterly disclosure items from 10-Q filings for targeted document comparison.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/sections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | No | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `form` | string | No | Form. |
| `items` | array<string> | No | Item ids to return, e.g. ["1A", "7"]. Default: all detected. |
| `max_chars` | number | No | Per-section text cap. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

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
  "count": 23,
  "detected_items": [
    {
      "char_count": 20723,
      "item": "1",
      "part": "I",
      "title": "Business"
    }
  ],
  "document_chars": 232477,
  "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
  "filing": {
    "acceptance_datetime": "2026-11-03T13:05:15.000Z",
    "accession_number": "0000320193-26-000026",
    "act": "34",
    "cik": "0000320193",
    "file_number": "001-36743",
    "filing_date": "2026-11-03",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm",
    "film_number": "261514222",
    "form": "10-K",
    "is_inline_xbrl": true,
    "is_xbrl": true,
    "items": [],
    "primary_document": "aapl-20260926.htm",
    "primary_document_description": "10-K",
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
    "report_date": "2026-09-26",
    "size_bytes": 10902198,
    "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm"
  },
  "observed_at_ms": 1797128962327,
  "sections": [
    {
      "canonical_title": "Business",
      "char_count": 20723,
      "item": "1",
      "part": "I",
      "text": "Company Background\nThe Company designs, manufactures and markets smartphones, personal computers, tablets, wearables and accessories, and sells a variety of ...",
      "title": "Business",
      "truncated": false
    }
  ],
  "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company.cik` | The Central Index Key of the filer formatted as a 10-digit string with leading zeros. |
| `count` | The total number of section items detected and parsed from the filing document. |
| `detected_items[].item` | The identifier of the filing item, such as '1', '1A', or '7'. |
| `filing.accession_number` | The unique SEC filing accession number formatted as a 20-character string. |
| `filing.filing_date` | The date the filing was accepted by the SEC in YYYY-MM-DD format. |
| `sections[].canonical_title` | The standardized name for the parsed section, such as 'Business' or 'Risk Factors'. |
| `sections[].text` | The extracted plain text content for the specified filing item. |
| `sections[].char_count` | The total character count of the text found within this section. |
| `sections[].truncated` | A boolean indicating whether the text was cut off by the max_chars parameter. |

### Notes

- Filers can be targeted using `cik`, `ticker`, `name`, or directly by a filing's `accession_number`.
- Section text length can be constrained using the `max_chars` parameter, which flags `sections[].truncated` as true when the limit is exceeded.
- To find accession numbers or browse other filing types, use [sec-edgar/filings](/apis/sec-edgar/filings).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/sections.json`](../../../catalog/models/sec-edgar/sections.json) · Store page: https://www.sandbase.ai/model/sec-edgar/sections
