# SEC EDGAR Company API: pricing, parameters and code examples

`sec-edgar/company` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category, state of incorporation, fiscal year end, addresses, former names and filing counts.

## Pricing

- **$0.01 per call** (USD)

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

Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category, state of incorporation, fiscal year end, addresses, former names and filing counts. Start here to get the CIK the other functions accept.

### When to use

Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category, state of incorporation, fiscal year end, addresses, former names and filing counts. Start here to get the CIK the other functions accept.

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

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/company.json`](../../../catalog/models/sec-edgar/company.json) · Store page: https://www.sandbase.ai/model/sec-edgar/company
