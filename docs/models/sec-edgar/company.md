# SEC EDGAR Company API: pricing, parameters and code examples

`sec-edgar/company` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category, state of incorporation, fiscal year end, addresses, former names and filing counts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/company"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/company', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/company", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/company", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |

## Details

This API resolves an SEC Central Index Key (CIK), ticker symbol, or company name to a full EDGAR filer profile. It returns identifiers, listed exchanges, Standard Industrial Classification (SIC) details, business and mailing addresses, filing statistics, and historical entity names. You can provide any one of the supported lookup parameters in the request body.

### Use cases

- Resolve a stock ticker or company name to its 10-digit CIK identifier before querying SEC filing endpoints.
- Retrieve an entity's current Standard Industrial Classification (SIC) code and industry description for peer grouping.
- Inspect past corporate name changes and their effective date ranges for historical tracking.
- Extract verified corporate headquarters addresses, state of incorporation, and IRS employer identification numbers (EIN).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_address": {
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "state_or_country_description": "CA",
    "street1": "ONE APPLE PARK WAY",
    "street2": null,
    "zip_code": "95014"
  },
  "category": "Large accelerated filer",
  "cik": "0000320193",
  "ein": "942404110",
  "entity_type": "operating",
  "exchanges": [
    "Nasdaq"
  ],
  "filing_count": 2289,
  "fiscal_year_end": "0925",
  "former_names": [
    {
      "from": "2007-01-10T05:00:00.000Z",
      "name": "APPLE INC",
      "to": "2019-08-05T04:00:00.000Z"
    }
  ],
  "investor_website": null,
  "latest_filing_date": "2026-12-10",
  "lei": null,
  "mailing_address": {
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "state_or_country_description": "CA",
    "street1": "ONE APPLE PARK WAY",
    "street2": null,
    "zip_code": "95014"
  },
  "name": "Apple Inc.",
  "observed_at_ms": 1797128946647,
  "phone": "(408) 996-1010",
  "sic": "3571",
  "sic_description": "Electronic Computers",
  "source_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000320193",
  "state_of_incorporation": "CA",
  "submissions_url": "https://data.sec.gov/submissions/CIK0000320193.json",
  "tickers": [
    "AAPL"
  ],
  "website": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cik` | The ten-digit zero-padded SEC Central Index Key identifier assigned to the filer. |
| `name` | The primary legal entity name currently registered on EDGAR. |
| `tickers[]` | Trading ticker symbols associated with the filer on public exchanges. |
| `exchanges[]` | Stock exchanges where the company's securities are listed, such as Nasdaq. |
| `sic` | The four-digit Standard Industrial Classification numerical code indicating the company's primary business activity. |
| `category` | The SEC filer category classification, such as 'Large accelerated filer'. |
| `fiscal_year_end` | The month and day the company's fiscal year ends, formatted as MMDD. |
| `former_names[].name` | A previous legal or registered name used by the entity. |
| `business_address.street1` | The primary street line for the company's physical business address. |
| `filing_count` | The total number of SEC filings submitted by this entity on record. |

### Notes

- Requests require at least one identifier (`cik`, `ticker`, or `name`); when providing `cik`, leading zeros are optional.
- The `ticker` parameter accepts standard punctuation formats, supporting both hyphenated and dotted variations like 'BRK-B' or 'BRK.B'.
- Use the resolved `cik` from this endpoint to query downstream filing history via [sec-edgar/filings](/apis/sec-edgar/filings) or [sec-edgar/filing](/apis/sec-edgar/filing).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/company.json`](../../../catalog/models/sec-edgar/company.json) · Store page: https://www.sandbase.ai/model/sec-edgar/company
