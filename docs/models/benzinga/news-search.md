# Benzinga News Search API: pricing, parameters and code examples

`benzinga/news-search` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Use for what was reported about a company or subject, and when.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/news-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/news-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/news-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/news-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/news-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | A single day to query, yyyy-mm-dd. Use it instead of dateFrom and dateTo when the caller names one date.  |
| `isin` | string |  | Comma-separated ISINs, maximum 50. Use it when the caller identifies companies by ISIN rather than ticker.  |
| `page` | number |  | Page offset, limited to 0-100000. Increase it to read past the first page of results rather than widening the date range.  |
| `sort` | string |  | Sort order as field:direction. Use created:asc to read a period forwards, or updated:desc when tracking edits.  |
| `cusips` | string |  | Comma-separated CUSIPs, maximum 50; requires a license agreement. Use only when the caller supplies CUSIPs.  |
| `dateTo` | string |  | Latest publication date, yyyy-mm-dd. Pair it with dateFrom to bound a period.  |
| `format` | string |  | Desired response format. Set text only when you want plain text rather than the default JSON structures.  |
| `region` | string |  | Region filter, for example 'ca' or 'canada' for Canadian content. Set it when the caller scopes the question to a market.  |
| `topics` | string |  | Comma-separated words or phrases matched against title, tags and body in that order of priority. Use it when the caller asks about a subject rather than a company.  |
| `authors` | string |  | Comma-separated authors. Set it to restrict to a particular desk or writer.  |
| `tickers` | string |  | Comma-separated ticker symbols, maximum 50. Set this whenever the caller names a company.  |
| `channels` | string |  | Comma-separated Benzinga channels to restrict to, for example Earnings or Analyst Ratings.  |
| `dateFrom` | string |  | Earliest publication date, yyyy-mm-dd. Set it whenever the caller asks about a period rather than a single day.  |
| `pageSize` | number |  | Stories to return, maximum 100. Raise it when you want a full day of coverage in one call.  |
| `importance` | string |  | Importance level filter. Set it when the caller only wants the market-moving stories.  |
| `updatedSince` | number |  | Unix timestamp in UTC; set it to your last sync time to pull only stories updated since then.  |
| `content_types` | string |  | Comma-separated content types. Set it when you need to keep the feed to a specific content type.  |
| `displayOutput` | string |  | How much of each story to return: headline only (default, with attribution and a Benzinga link), abstract (headline plus teaser) or full body text. Set full only when you need to quote the story.  |
| `importanceRank` | number |  | Importance rank from 1 to 5. Set a low number to keep only the highest-ranked stories.  |
| `primaryTickers` | string |  | Comma-separated primary ticker symbols. Use it instead of tickers when you want only stories whose primary subject is that company.  |
| `publishedSince` | number |  | Unix timestamp in UTC; set it to pull and sort by stories published since that moment.  |
| `topic_group_by` | string |  | Logical operator for the topics query. Set and when every topic must appear, or leave as or to match any.  |

## Details

This API returns Benzinga news articles sorted in reverse chronological order, including metadata such as tagged stock tickers, topic channels, authors, and article URLs. Queries can be run against the full newswire or filtered by company identifiers, topic keywords, channels, importance level, and publication dates. Callers can also choose whether to return headlines only, abstracts, or complete article bodies.

### Use cases

- Retrieve news articles tagged to specific stock tickers over a defined date range.
- Poll for news stories published or updated since a given Unix timestamp for feed synchronization.
- Filter the news stream to specific editorial categories such as Earnings or Analyst Ratings.
- Search for news coverage on macro topics using keyword matching across titles, tags, and article bodies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/news-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset, limited to 0-100000. Increase it to read past the first page of results rather than widening the date range. |
| `pageSize` | number | No | Stories to return, maximum 100. Raise it when you want a full day of coverage in one call. |
| `displayOutput` | string | No | How much of each story to return: headline only (default, with attribution and a Benzinga link), abstract (headline plus teaser) or full body text. Set full only when you need to quote the story. |
| `date` | string | No | A single day to query, yyyy-mm-dd. Use it instead of dateFrom and dateTo when the caller names one date. |
| `dateFrom` | string | No | Earliest publication date, yyyy-mm-dd. Set it whenever the caller asks about a period rather than a single day. |
| `dateTo` | string | No | Latest publication date, yyyy-mm-dd. Pair it with dateFrom to bound a period. |
| `updatedSince` | number | No | Unix timestamp in UTC; set it to your last sync time to pull only stories updated since then. |
| `publishedSince` | number | No | Unix timestamp in UTC; set it to pull and sort by stories published since that moment. |
| `sort` | string | No | Sort order as field:direction. Use created:asc to read a period forwards, or updated:desc when tracking edits. |
| `isin` | string | No | Comma-separated ISINs, maximum 50. Use it when the caller identifies companies by ISIN rather than ticker. |
| `cusips` | string | No | Comma-separated CUSIPs, maximum 50; requires a license agreement. Use only when the caller supplies CUSIPs. |
| `tickers` | string | No | Comma-separated ticker symbols, maximum 50. Set this whenever the caller names a company. |
| `primaryTickers` | string | No | Comma-separated primary ticker symbols. Use it instead of tickers when you want only stories whose primary subject is that company. |
| `channels` | string | No | Comma-separated Benzinga channels to restrict to, for example Earnings or Analyst Ratings. |
| `topics` | string | No | Comma-separated words or phrases matched against title, tags and body in that order of priority. Use it when the caller asks about a subject rather than a company. |
| `topic_group_by` | string | No | Logical operator for the topics query. Set and when every topic must appear, or leave as or to match any. |
| `authors` | string | No | Comma-separated authors. Set it to restrict to a particular desk or writer. |
| `content_types` | string | No | Comma-separated content types. Set it when you need to keep the feed to a specific content type. |
| `format` | string | No | Desired response format. Set text only when you want plain text rather than the default JSON structures. |
| `importance` | string | No | Importance level filter. Set it when the caller only wants the market-moving stories. |
| `importanceRank` | number | No | Importance rank from 1 to 5. Set a low number to keep only the highest-ranked stories. |
| `region` | string | No | Region filter, for example 'ca' or 'canada' for Canadian content. Set it when the caller scopes the question to a market. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "author": "Kaustubh Bagalkote",
    "channels": [
      {
        "name": "Markets"
      }
    ],
    "created": "Sun, 13 Dec 2026 17:18:26 -0400",
    "id": 64105469,
    "image": [
      {
        "alt": "A Micron computer chip with gold contacts sits on a dark circuit board, representing technology and innovation.",
        "size": "thumb",
        "url": "https://cdn.benzinga.com/files/images/story/2026/12/13/Image-Of-A-Micron-High-Bandwidth-Memory-.jpg?width=250&height=187"
      }
    ],
    "importance_rank": 2,
    "stocks": [
      {
        "exchange": "NYSE",
        "gics": "Information Technology/Software & Services/Software/Systems Software",
        "gics_code": "45103020",
        "name": "ORCL",
        "sector": "Information Technology"
      }
    ],
    "tags": [
      {
        "name": "Why It's Moving"
      }
    ],
    "title": "Micron Technology Could Swing $94.9 Billion After Earnings",
    "updated": "Sun, 13 Dec 2026 17:18:26 -0400",
    "url": "https://www.benzinga.com/trading-ideas/movers/26/12/64105469/micron-technology-could-swing-94-9-billion-after-earnings"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].id` | Unique integer identifier for the news story. |
| `[].title` | Headline of the article. |
| `[].author` | Byline name of the reporter or editorial desk. |
| `[].created` | RFC 2822 publication date and time string including timezone offset. |
| `[].importance_rank` | Integer importance rating from 1 to 5, where lower numbers indicate higher market importance. |
| `[].channels[].name` | Category channel under which the story is filed, such as Markets, Movers, or Earnings. |
| `[].stocks[].name` | Ticker symbol of a company tagged in the article. |
| `[].stocks[].exchange` | Stock exchange where the tagged company trades, such as NYSE or NASDAQ. |
| `[].url` | Web URL pointing to the full story on Benzinga. |

### Notes

- Single-day queries accept 'yyyy-mm-dd' format in the date parameter, while time-based synchronization requires UTC Unix timestamps in updatedSince or publishedSince.
- Pagination uses page (offset from 0 to 100,000) and pageSize (maximum 100 stories per call).
- Filter parameters such as tickers, isin, and cusips accept comma-separated strings of up to 50 identifiers per request.
- For structured analyst recommendations and upgrades instead of news text, query [benzinga/calendar-ratings](/apis/benzinga/calendar-ratings).
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/news-search.json`](../../../catalog/models/benzinga/news-search.json) · Store page: https://www.sandbase.ai/model/benzinga/news-search
