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

Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer, class, CUSIP, value, shares or principal, put/call, discretion, voting authority). Defaults to the latest 13F-HR; pick a quarter with report_date or a filing with accession_number. Values are whole USD for filings since 2023-01-03 and thousands before.

### When to use

Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer, class, CUSIP, value, shares or principal, put/call, discretion, voting authority). Defaults to the latest 13F-HR; pick a quarter with report_date or a filing with accession_number. Values are whole USD for filings since 2023-01-03 and thousands before.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/holdings-13f" \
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
| `include_amendments` | boolean | No | Include amendments. |
| `limit` | number | No | Limit. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `offset` | number | No | Offset. |
| `report_date` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 89,
  "filing": {
    "acceptance_datetime": "2026-08-14T20:05:04.000Z",
    "accession_number": "0001193125-26-352200",
    "act": "34",
    "cik": "0001067983",
    "file_number": "028-04545",
    "filing_date": "2026-08-14",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526352200/0001193125-26-352200-index.htm",
    "film_number": "261281164",
    "form": "13F-HR",
    "is_inline_xbrl": false,
    "is_xbrl": false,
    "items": [],
    "primary_document": "xslForm13F_X02/primary_doc.xml",
    "primary_document_description": null,
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526352200/xslForm13F_X02/primary_doc.xml",
    "report_date": "2026-06-30",
    "size_bytes": 51654,
    "source_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526352200/0001193125-26-352200-index.htm"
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
      "value": 577211815,
      "voting_authority": {
        "none": 0,
        "shared": 0,
        "sole": 12561737
      }
    }
  ],
  "information_table_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526352200/56757.xml",
  "manager": {
    "cik": "0001067983",
    "name": "BERKSHIRE HATHAWAY INC",
    "tickers": [
      "BRK-B"
    ]
  },
  "next_offset": null,
  "observed_at_ms": 1788900000000,
  "offset": 0,
  "source_url": "https://www.sec.gov/Archives/edgar/data/1067983/000119312526352200/56757.xml",
  "total_holdings": 89,
  "total_value": 299253556246,
  "value_unit": "USD"
}
```

### Notes

- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/holdings-13f.json`](../../../catalog/models/sec-edgar/holdings-13f.json) · Store page: https://www.sandbase.ai/model/sec-edgar/holdings-13f
