# SEC EDGAR Product Revenue API: pricing, parameters and code examples

`sec-edgar/product-revenue` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Reported sales of a named drug or product (Keytruda, Opdivo, Enhertu, Trikafta) by quarter, half-year or year as the company filed them with the SEC, including alliance and collaboration revenue lines and the US or…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/product-revenue"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/product-revenue', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/product-revenue", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/product-revenue", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/product-revenue` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Latest filing date of the reports read. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `from` | string |  | Earliest filing date of the reports read. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `forms` | array |  | Report forms to read; all five when omitted. A 6-K counts only when EDGAR flags it as XBRL.  |
| `limit` | number |  | Reports to read, newest first.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `product` | string |  | Keep products whose label or member name contains this, case-insensitively (opdivo, keytruda, enhertu). Omit for every product the filing reports.  |
| `accession_number` | string |  | Read this one filing instead of the newest reports. Not combined with forms, from, to or limit. Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This API extracts product-level revenue breakdowns directly from the XBRL archives of SEC filings such as 10-K, 10-Q, 20-F, 40-F, and tagged 6-K reports. It requires a company identifier such as cik, ticker, or name, or an exact accession_number for a single filing. Queries can be filtered by product name, filing forms, and report date ranges.

### Use cases

- Track quarterly and annual sales for specific pharmaceutical drugs or hardware lines as reported in SEC filings.
- Analyze historical segment revenue splits across products and geographic dimensions over multi-year periods.
- Verify product-level revenue contributions against official XBRL concept definitions and taxonomies.
- Monitor newly filed periodic reports for newly introduced product lines or updated revenue breakdowns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/product-revenue" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | No | Read this one filing instead of the newest reports. Not combined with forms, from, to or limit. Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `forms` | array<string> | No | Report forms to read; all five when omitted. A 6-K counts only when EDGAR flags it as XBRL. |
| `from` | string | No | Earliest filing date of the reports read. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `limit` | number | No | Reports to read, newest first. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `product` | string | No | Keep products whose label or member name contains this, case-insensitively (opdivo, keytruda, enhertu). Omit for every product the filing reports. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |
| `to` | string | No | Latest filing date of the reports read. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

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
  "count": 18,
  "filings": [
    {
      "accession_number": "0000320193-26-000026",
      "description": "10-K",
      "filing_date": "2026-11-03",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm",
      "form": "10-K",
      "kind": "report",
      "note": null,
      "primary_document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
      "report_date": "2026-09-26",
      "revenue_rows": 18,
      "status": "read",
      "unreadable_facts": 0,
      "xbrl_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-xbrl.zip"
    }
  ],
  "license": {
    "attribution": "Source: U.S. Securities and Exchange Commission, EDGAR. Figures as each company reported them in the XBRL financial data of its filings.",
    "name": "Public information (SEC EDGAR)",
    "url": "https://www.sec.gov/about/privacy-information"
  },
  "observed_at_ms": 1797128960331,
  "products_reported": [
    "Mac"
  ],
  "query": {
    "accession_number": null,
    "forms": [
      "10-K"
    ],
    "from": null,
    "limit": 1,
    "product": null,
    "to": null
  },
  "revenue": [
    {
      "accession_number": "0000320193-26-000026",
      "concept": "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax",
      "concept_label": "Revenue from Contract with Customer, Excluding Assessed Tax",
      "decimals": -6,
      "dimensions": [],
      "end": "2026-09-26",
      "filing_date": "2026-11-03",
      "form": "10-K",
      "geography": null,
      "geography_member": null,
      "months": 12,
      "product": "Mac",
      "product_member": "aapl:MacMember",
      "start": "2025-09-28",
      "unit": "USD",
      "value": 37929000000
    }
  ],
  "source_url": "https://data.sec.gov/submissions/CIK0000320193.json",
  "truncated": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company.cik` | The 10-digit Central Index Key assigned to the company by the SEC, padded with leading zeros. |
| `products_reported[]` | A list of unique product or service labels identified in the processed filings. |
| `filings[].accession_number` | The unique SEC filing accession number formatted as ten digits, two digits, and six digits separated by hyphens. |
| `filings[].revenue_rows` | The total count of product revenue facts extracted from the filing's XBRL archive. |
| `revenue[].product` | The company-defined product name assigned to the XBRL product axis member. |
| `revenue[].concept` | The full XBRL taxonomy concept tag under which the revenue fact was classified. |
| `revenue[].value` | The raw numeric revenue amount reported for the period, stated in the currency given by the unit field. |
| `revenue[].start` | The start date of the reporting period formatted as YYYY-MM-DD. |
| `revenue[].end` | The end date of the reporting period formatted as YYYY-MM-DD. |
| `revenue[].months` | The duration of the reporting period in months, such as 3, 6, 9, or 12. |

### Notes

- Filings lacking XBRL data—such as standard 8-K releases or foreign quarterly releases on Form 6-K—appear as results announcements without revenue figures; use [sec-edgar/filing](/apis/sec-edgar/filing) or [sec-edgar/search](/apis/sec-edgar/search) to inspect their raw document text.
- When querying by accession_number, do not pass forms, from, to, or limit.
- The product filter matches substring labels and member names case-insensitively, meaning a search for 'Mac' matches 'Mac' and 'MacBook'.
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/product-revenue.json`](../../../catalog/models/sec-edgar/product-revenue.json) · Store page: https://www.sandbase.ai/model/sec-edgar/product-revenue
