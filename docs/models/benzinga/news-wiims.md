# Benzinga News Wiims API: pricing, parameters and code examples

`benzinga/news-wiims` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.09 per call · **Modes:** sync

Use this to answer why a stock moved: WIIMs are the short attributed explanations Benzinga files against a ticker's price action.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.09)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/news-wiims"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/news-wiims', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/news-wiims", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/news-wiims", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/news-wiims` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | A single day to query, yyyy-mm-dd. Use it when the caller asks why a stock moved on a specific date.  |
| `isin` | string |  | Comma-separated ISINs, maximum 50. Use when the caller identifies companies by ISIN.  |
| `page` | number |  | Page offset, limited to 0-100000. Increase it to page further back rather than widening the date range.  |
| `sort` | string |  | Sort order as field:direction. Use created:asc to read a session forwards.  |
| `cusips` | string |  | Comma-separated CUSIPs, maximum 50; requires a license agreement.  |
| `dateTo` | string |  | Latest publication date, yyyy-mm-dd. Pair it with dateFrom to bound a period.  |
| `format` | string |  | Desired response format. Set text only when you want plain text rather than JSON structures.  |
| `region` | string |  | Region filter, for example 'ca' or 'canada' for Canadian content.  |
| `topics` | string |  | Comma-separated words or phrases matched against title, tags and body in that order of priority.  |
| `authors` | string |  | Comma-separated authors. Set it to restrict to a particular desk.  |
| `tickers` | string |  | Comma-separated ticker symbols, maximum 50. Set this whenever the caller names a company.  |
| `dateFrom` | string |  | Earliest publication date, yyyy-mm-dd. Set it when the caller asks about a period.  |
| `pageSize` | number |  | Number of WIIM items returned, maximum 100. Raise it when scanning a whole session's movers.  |
| `importance` | string |  | Importance level filter. Set it when the caller wants only the more significant move explanations.  |
| `updatedSince` | number |  | Unix timestamp in UTC; set it to your last sync time to pull only items updated since then.  |
| `content_types` | string |  | Comma-separated content types. Set it when you need to keep the feed to a specific content type.  |
| `displayOutput` | string |  | How much of each item to return: headline only, abstract (headline plus teaser) or full body. WIIMs are short, so abstract is usually enough.  |
| `importanceRank` | number |  | Importance rank from 1 to 5. Set a low number to keep only the highest-ranked items.  |
| `primaryTickers` | string |  | Comma-separated primary ticker symbols; use it to keep only items whose primary subject is that company.  |
| `publishedSince` | number |  | Unix timestamp in UTC; set it to pull and sort by items published since that moment, which suits intraday polling.  |
| `topic_group_by` | string |  | Logical operator for the topics query. Set and when every topic must appear.  |

## Details

This API returns Benzinga's "Why Is It Moving" (WIIM) feed, providing concise, attributed explanations for stock price movements sorted newest first. Requests can be filtered by ticker symbols, dates, publication timestamps, topics, or importance rankings, with optional parameters to control pagination and the level of text detail returned.

### Use cases

- Display real-time driver explanations next to anomalous intraday stock price movements in a trading interface.
- Poll updates by timestamp to maintain an internal feed of market-moving stock news.
- Review historical catalysts for specific tickers during end-of-day portfolio attribution analysis.
- Filter market mover commentary by sector or GICS classification to understand thematic industry rallies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/news-wiims" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset, limited to 0-100000. Increase it to page further back rather than widening the date range. |
| `pageSize` | number | No | Number of WIIM items returned, maximum 100. Raise it when scanning a whole session's movers. |
| `displayOutput` | string | No | How much of each item to return: headline only, abstract (headline plus teaser) or full body. WIIMs are short, so abstract is usually enough. |
| `date` | string | No | A single day to query, yyyy-mm-dd. Use it when the caller asks why a stock moved on a specific date. |
| `dateFrom` | string | No | Earliest publication date, yyyy-mm-dd. Set it when the caller asks about a period. |
| `dateTo` | string | No | Latest publication date, yyyy-mm-dd. Pair it with dateFrom to bound a period. |
| `updatedSince` | number | No | Unix timestamp in UTC; set it to your last sync time to pull only items updated since then. |
| `publishedSince` | number | No | Unix timestamp in UTC; set it to pull and sort by items published since that moment, which suits intraday polling. |
| `sort` | string | No | Sort order as field:direction. Use created:asc to read a session forwards. |
| `isin` | string | No | Comma-separated ISINs, maximum 50. Use when the caller identifies companies by ISIN. |
| `cusips` | string | No | Comma-separated CUSIPs, maximum 50; requires a license agreement. |
| `tickers` | string | No | Comma-separated ticker symbols, maximum 50. Set this whenever the caller names a company. |
| `primaryTickers` | string | No | Comma-separated primary ticker symbols; use it to keep only items whose primary subject is that company. |
| `topics` | string | No | Comma-separated words or phrases matched against title, tags and body in that order of priority. |
| `topic_group_by` | string | No | Logical operator for the topics query. Set and when every topic must appear. |
| `authors` | string | No | Comma-separated authors. Set it to restrict to a particular desk. |
| `content_types` | string | No | Comma-separated content types. Set it when you need to keep the feed to a specific content type. |
| `format` | string | No | Desired response format. Set text only when you want plain text rather than JSON structures. |
| `importance` | string | No | Importance level filter. Set it when the caller wants only the more significant move explanations. |
| `importanceRank` | number | No | Importance rank from 1 to 5. Set a low number to keep only the highest-ranked items. |
| `region` | string | No | Region filter, for example 'ca' or 'canada' for Canadian content. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "author": "Benzinga Newsdesk",
    "body": "",
    "channels": [
      {
        "name": "WIIM"
      }
    ],
    "created": "Fri, 11 Dec 2026 17:41:42 -0400",
    "id": 64099372,
    "image": [],
    "importance_rank": 1,
    "stocks": [
      {
        "exchange": "NASDAQ",
        "gics": "Health Care/Health Care Equipment & Services/Health Care Providers & Services/Health Care Services",
        "gics_code": "35102015",
        "name": "RDNT",
        "sector": "Health Care"
      }
    ],
    "tags": [],
    "teaser": "",
    "title": "RadNet shares are trading lower after the company disclosed  cybersecurity incidents affecting DeepHealth. The company announced it incurred, and expects to ...",
    "updated": "Fri, 11 Dec 2026 17:41:42 -0400",
    "url": "https://www.benzinga.com/quote/RDNT"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].id` | Unique integer identifier for the news item. |
| `[].title` | The headline providing the concise explanation for the stock's price action. |
| `[].author` | The desk or individual author attributed to writing the update, such as 'Benzinga Newsdesk'. |
| `[].created` | Publication timestamp formatted as an RFC 2822 date-time string with timezone offset. |
| `[].importance_rank` | Integer importance rank from 1 to 5, where lower numbers designate higher significance. |
| `[].stocks[].name` | Stock ticker symbol associated with the explanation. |
| `[].stocks[].exchange` | Stock exchange where the ticker trades, such as NASDAQ or AMEX. |
| `[].stocks[].gics` | Full Global Industry Classification Standard (GICS) classification path for the company. |
| `[].stocks[].sector` | Broad economic sector category for the stock, such as 'Health Care' or 'Industrials'. |
| `[].url` | Web URL linking to the relevant Benzinga quote or coverage page. |

### Notes

- Pagination is controlled using the `page` parameter (0–100,000) alongside `pageSize`, which supports a maximum of 100 items per call.
- Ticker, ISIN, and CUSIP identifier filters accept comma-separated strings with a limit of up to 50 values per request.
- For broader full-article news coverage, use [benzinga/news-search](/apis/benzinga/news-search); for direct company announcements, use [benzinga/news-press-releases](/apis/benzinga/news-press-releases).
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.09 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/news-wiims.json`](../../../catalog/models/benzinga/news-wiims.json) · Store page: https://www.sandbase.ai/model/benzinga/news-wiims
