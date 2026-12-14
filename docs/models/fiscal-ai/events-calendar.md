# Fiscal.ai Events Calendar API: pricing, parameters and code examples

`fiscal-ai/events-calendar` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to answer who reports when.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/events-calendar"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/events-calendar', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/events-calendar", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/events-calendar", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/events-calendar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `page` | number |  | Page number, 1-indexed. Spelled `page` here, where every other Fiscal.ai list takes `pageNumber`.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `sector` | string |  | GICS sector, to restrict the calendar by industry.  |
| `status` | string |  | Restrict by event status: confirmed, estimated, projected or reported. See `eventStatus` for what each means.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `country` | string |  | ISO country code of the headquarters, to restrict the calendar by geography.  |
| `endDate` | string |  | Inclusive end of the event window, ISO 8601.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `startDate` | string |  | Inclusive start of the event window, ISO 8601.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

This API returns past and upcoming corporate earnings events sorted chronologically by event date. It requires no parameters by default to return a global calendar across all companies, but requests can be narrowed using company identifiers like `fscl` or `companyKey`, date ranges, country, sector, or status. Pagination parameters `page` and `pageSize` control list navigation.

### Use cases

- Populating a forward-looking earnings calendar dashboard across global equity markets.
- Monitoring upcoming report dates and trading session timing for a watch list of tickers.
- Screening for confirmed earnings releases occurring within a specific date window.
- Reviewing historical reporting schedules and associated fiscal periods for a company.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/events-calendar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
| `country` | string | No | ISO country code of the headquarters, to restrict the calendar by geography. |
| `sector` | string | No | GICS sector, to restrict the calendar by industry. |
| `startDate` | string | No | Inclusive start of the event window, ISO 8601. |
| `endDate` | string | No | Inclusive end of the event window, ISO 8601. |
| `status` | string | No | Restrict by event status: confirmed, estimated, projected or reported. See `eventStatus` for what each means. |
| `page` | number | No | Page number, 1-indexed. Spelled `page` here, where every other Fiscal.ai list takes `pageNumber`. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "companyFiscalIdentifier": "FSCLC4GKS6VBK851",
      "companyKey": "NASDAQ_RICK",
      "dateWindow": null,
      "displayNameEnglish": "RCI Hospitality Holdings, Inc.",
      "eventDate": "2026-12-14",
      "eventDatetimeUtc": null,
      "eventGroupId": "7b9debe130d3586f",
      "eventId": "d552d805d4d0f4ac",
      "eventRole": "earnings_call_for_results",
      "eventSession": "after_close",
      "eventStatus": "estimated",
      "eventTime": null,
      "eventTimezone": null,
      "eventType": "earnings",
      "fiscalQuarter": 4,
      "fiscalYear": 2026,
      "headquartersCountryCode": "US",
      "marketCapUsd": 207701065,
      "periodDuration": {
        "amount": 12,
        "unit": "month"
      },
      "periodLabel": "FY 2026",
      "periodType": "annual",
      "primaryListing": {
        "exchangeCode": "NASDAQ",
        "exchangeName": "Nasdaq Stock Market",
        "operatingMic": "XNAS",
        "ticker": "RICK"
      },
      "reportDate": "2026-09-30",
      "sector": "Consumer Discretionary",
      "title": "FY 2026 Earnings Call"
    }
  ],
  "meta": {
    "hasMore": true,
    "nextPage": 2,
    "page": 1,
    "pageSize": 250,
    "publicationVersion": "1797149918~20261213T081508943919Z~not-read~1797100024",
    "returnedCount": 250,
    "totalCount": 89760
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].eventDate` | The date of the scheduled or past earnings event in ISO 8601 YYYY-MM-DD format. |
| `data[].eventStatus` | Status of the scheduled date, indicating whether it is confirmed, estimated, projected, or reported. |
| `data[].eventSession` | Timing of the event relative to market trading hours, such as after_close. |
| `data[].eventRole` | The specific nature of the event, such as earnings_call_for_results or financial_results_release. |
| `data[].periodLabel` | Human-readable label for the financial period being reported, such as Q2 2027 or FY 2026. |
| `data[].marketCapUsd` | Market capitalization of the issuing company expressed in US dollars. |
| `data[].primaryListing.ticker` | Ticker symbol on the primary exchange listing. |
| `meta.nextPage` | The 1-indexed page number for the subsequent batch of results, omitted when on the last page. |

### Notes

- Pagination is configured via the `page` (1-indexed) and `pageSize` parameters (defaults to and capped at 250); pagination metadata is returned in `meta` rather than `pagination`.
- Dates marked with an `eventStatus` of estimated or projected are subject to change as companies issue formal announcements.
- For completed events, you can fetch spoken conference call text using [fiscal-ai/events-transcript](/apis/fiscal-ai/events-transcript).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/events-calendar.json`](../../../catalog/models/fiscal-ai/events-calendar.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/events-calendar
