# Fiscal.ai Company Shares Outstanding API: pricing, parameters and code examples

`fiscal-ai/company-shares-outstanding` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Call when a per-share figure has to be computed, or when a dual-class structure means the headline share count is misleading.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-shares-outstanding"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-shares-outstanding', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-shares-outstanding", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-shares-outstanding", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-shares-outstanding` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

This endpoint returns historical and point-in-time share counts broken down by share class as reported in company regulatory filings. It accepts company identifiers including the Fiscal.ai identifier (`fscl`), `companyKey`, ticker and exchange, CUSIP, ISIN, FIGI, or SEC CIK. It is primarily used to evaluate capital structure and compute exact per-share metrics.

### Use cases

- Calculate custom per-share financial metrics when standard headline counts are insufficient.
- Evaluate equity dilution and voting power across multiple share classes in dual-class companies.
- Verify the source filing and precise record date for reported shares outstanding figures.
- Track historical changes in share count across consecutive quarterly and annual regulatory filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-shares-outstanding" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companyKey": "NASDAQ_AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fscl` | string | No | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls. |
| `companyKey` | string | No | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`. |
| `ticker` | string | No | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it. |
| `exchange` | string | No | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing. |
| `cusip` | string | No | CUSIP of the security. Licensed identifier. |
| `isin` | string | No | ISIN of the security. Licensed identifier. |
| `figi` | string | No | OpenFIGI identifier of the security. Licensed identifier. |
| `cik` | string | No | SEC Central Index Key. Use when a company has no ticker, or after a rename. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "date": "2026-10-23",
    "shareClasses": [
      {
        "conversionRate": 1,
        "isMainShareClass": true,
        "shareClass": "Common Stock",
        "sharesOutstanding": 14532182000,
        "sourceDocument": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/pdf?companyKey=NASDAQ_AAPL"
      }
    ],
    "totalSharesOutstanding": 14532182000
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].date` | The balance sheet or filing record date for the share count, formatted as YYYY-MM-DD. |
| `[].totalSharesOutstanding` | The combined total number of shares outstanding across all classes as of the given date. |
| `[].shareClasses[]` | An array of objects detailing individual share classes and their specific share counts. |
| `[].shareClasses[].shareClass` | The formal name of the equity class, such as 'Common Stock'. |
| `[].shareClasses[].isMainShareClass` | A boolean indicating whether this class represents the primary traded equity class. |
| `[].shareClasses[].sharesOutstanding` | The total number of shares outstanding specifically for this share class. |
| `[].shareClasses[].conversionRate` | The conversion multiplier relative to the primary common stock. |
| `[].shareClasses[].sourceDocument` | A URL linking directly to the source regulatory filing document where the count was published. |

### Notes

- Pass a single identifier; `fscl` is recommended because it persists across ticker changes and corporate renamings.
- When querying via `ticker`, always pair it with the corresponding `exchange` or use `companyKey` formatted as `EXCHANGE_TICKER`.
- To pair share counts with broader company metadata or market cap, cross-reference data using [fiscal-ai/company-profile](/apis/fiscal-ai/company-profile) or check filed documents directly via [fiscal-ai/filings-list](/apis/fiscal-ai/filings-list).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-shares-outstanding.json`](../../../catalog/models/fiscal-ai/company-shares-outstanding.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-shares-outstanding
