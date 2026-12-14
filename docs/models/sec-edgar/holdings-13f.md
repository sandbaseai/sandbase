# SEC EDGAR Holdings 13F API: pricing, parameters and code examples

`sec-edgar/holdings-13f` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer, class, CUSIP, value, shares or principal, put/call, discretion, voting authority).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/holdings-13f"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/holdings-13f', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/holdings-13f", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/holdings-13f", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/holdings-13f` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `report_date` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `accession_number` | string |  | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |
| `include_amendments` | boolean |  | Include amendments.  |

## Details

This API retrieves Form 13F-HR institutional investment manager holdings parsed from EDGAR XML information tables. It returns position-level data including issuer, CUSIP, share count, market value, and voting authority for a designated filer. Filers can be identified using an SEC CIK, company name, ticker, or filing accession number.

### Use cases

- Track quarterly portfolio changes of major institutional investment managers.
- Identify which institutional managers hold shares or options in a specific issuer.
- Extract reported share counts and market valuations for equity position modeling.
- Audit manager investment discretion and voting authority across underlying funds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/holdings-13f" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "1067983"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | No | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `include_amendments` | boolean | No | Include amendments. |
| `limit` | number | No | Limit. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `offset` | number | No | Offset. |
| `report_date` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 89,
  "filing": {
    "acceptance_datetime": "2026-11-16T21:00:04.000Z",
    "accession_number": "0001193125-26-463399",
    "act": "34",
    "cik": "0001067983",
    "file_number": "028-04545",
    "filing_date": "2026-11-16",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/0001193125-26-463399-index.htm",
    "film_number": "261560111",
    "form": "13F-HR",
    "is_inline_xbrl": false,
    "is_xbrl": false,
    "items": [],
    "primary_document": "xslForm13F_X02/primary_doc.xml",
    "primary_document_description": null,
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/xslForm13F_X02/primary_doc.xml",
    "report_date": "2026-09-30",
    "size_bytes": 51665,
    "source_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/0001193125-26-463399-index.htm"
  },
  "has_more": false,
  "holdings": [
    {
      "class": "COM",
      "cusip": "02005N100",
      "figi": null,
      "investment_discretion": "DFND",
      "issuer": "ALLY FINL INC",
      "other_managers": [
        "4"
      ],
      "put_call": null,
      "shares_or_principal": 12561737,
      "shares_or_principal_type": "SH",
      "value": 472572546,
      "voting_authority": {
        "none": 0,
        "shared": 0,
        "sole": 12561737
      }
    }
  ],
  "information_table_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/60471.xml",
  "manager": {
    "cik": "0001067983",
    "name": "BERKSHIRE HATHAWAY INC",
    "tickers": [
      "BRK-B"
    ]
  },
  "next_offset": null,
  "observed_at_ms": 1797262182852,
  "offset": 0,
  "source_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526463399/60471.xml",
  "total_holdings": 89,
  "total_value": 304196581325,
  "value_unit": "USD"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `filing.accession_number` | The unique SEC EDGAR accession number assigned to the Form 13F-HR filing. |
| `filing.report_date` | The end date of the calendar quarter covered by the filing in YYYY-MM-DD format. |
| `holdings[].issuer` | The legal name of the security issuer reported in the information table. |
| `holdings[].cusip` | The 9-character CUSIP identifier of the reported security. |
| `holdings[].value` | The total market value of the position, reported in whole USD for filings from 2023-01-03 onward and in thousands of USD for earlier filings. |
| `holdings[].shares_or_principal` | The quantity of shares or principal amount held in the reported position. |
| `holdings[].shares_or_principal_type` | The unit type for the holding count, such as 'SH' for shares or 'PRN' for principal amount. |
| `holdings[].voting_authority.sole` | The number of shares over which the investment manager holds sole voting authority. |
| `total_value` | The aggregated market value of all holdings included in the filing, expressed in the currency designated by value_unit. |
| `value_unit` | The currency denomination of the holding values, typically USD. |

### Notes

- Position values are reported in whole USD for filings submitted on or after 2023-01-03, while filings submitted prior to that date report values rounded to thousands of USD.
- Pagination is controlled using the `limit` and `offset` request parameters, with `has_more` indicating if additional positions exist.
- By default, the endpoint returns the latest Form 13F-HR, but specific filings can be selected by passing a `report_date` (YYYY-MM-DD) or an `accession_number`.
- To look up related filing metadata or primary document URLs for a filer, refer to [sec-edgar/filings](/apis/sec-edgar/filings).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/holdings-13f.json`](../../../catalog/models/sec-edgar/holdings-13f.json) · Store page: https://www.sandbase.ai/model/sec-edgar/holdings-13f
