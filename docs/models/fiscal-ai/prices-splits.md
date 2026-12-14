# Fiscal.ai Prices Splits API: pricing, parameters and code examples

`fiscal-ai/prices-splits` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to explain a discontinuity, or to reconcile against a price series from elsewhere that is not split-adjusted.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/prices-splits"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/prices-splits', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/prices-splits", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/prices-splits", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/prices-splits` with the body above minus `model`.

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

This endpoint returns a historical list of stock splits and stock dividends for a specified company. Requests require an identifier such as `companyKey`, `fscl`, a `ticker` with `exchange`, or security identifiers like `cik`, `isin`, `cusip`, or `figi`.

### Use cases

- Identify corporate actions responsible for abrupt price drops in unadjusted historical share series.
- Reconcile raw trade records against unadjusted price feeds from third-party sources.
- Calculate historical share quantities held before and after corporate restructuring events.
- Audit portfolio share distributions across historical stock dividend execution dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/prices-splits" \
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
    "announceDate": "2020-07-30",
    "exDate": "2020-08-31",
    "payDate": null,
    "rate": 4,
    "recordDate": "2020-08-24",
    "splitType": "Stock Split"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].announceDate` | The date the company announced the split or stock dividend, formatted as YYYY-MM-DD, or null if unrecorded. |
| `[].exDate` | The ex-date on or after which the stock trades at the new split-adjusted price, formatted as YYYY-MM-DD. |
| `[].payDate` | The distribution date when split shares were issued to shareholders, formatted as YYYY-MM-DD, or null if unavailable. |
| `[].rate` | The split multiplier factor, such as 4 for a 4-for-1 forward stock split. |
| `[].recordDate` | The date determining which registered shareholders are eligible to receive split shares, formatted as YYYY-MM-DD. |
| `[].splitType` | The classification of the corporate action, such as 'Stock Split'. |

### Notes

- Historical price data returned by [fiscal-ai/prices-daily](/apis/fiscal-ai/prices-daily) is already split-adjusted, so this endpoint is not needed to adjust prices from that feed.
- Identification requires at least one parameter; `fscl` persists across ticker changes and corporate renamings, while `companyKey` joins the exchange code and ticker with an underscore.
- The endpoint returns an empty array if the requested company has no recorded stock splits or stock dividends.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/prices-splits.json`](../../../catalog/models/fiscal-ai/prices-splits.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/prices-splits
