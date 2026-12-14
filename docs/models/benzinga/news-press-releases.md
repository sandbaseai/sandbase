# Benzinga News Press Releases API: pricing, parameters and code examples

`benzinga/news-press-releases` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use this for company-issued announcements as distributed over the wires (PRNewswire, Globe Newswire, Business Wire, ACCESS Newswire, Newsfile), the primary-source wording behind a story, including licensing,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/news-press-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/news-press-releases', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/news-press-releases", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/news-press-releases", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/news-press-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | A single day to query, yyyy-mm-dd. Use it instead of dateFrom and dateTo when the caller names one date.  |
| `isin` | string |  | Comma-separated ISINs, maximum 50. Use it when the caller identifies companies by ISIN rather than ticker.  |
| `page` | number |  | Page offset, limited to 0-100000. Increase it to page past the first batch rather than widening the date range.  |
| `sort` | string |  | Sort order as field:direction. Use created:asc to read a period forwards, or updated:desc when tracking edits.  |
| `cusips` | string |  | Comma-separated CUSIPs, maximum 50; requires a license agreement. Use only when the caller supplies CUSIPs.  |
| `dateTo` | string |  | Latest publication date, yyyy-mm-dd. Pair it with dateFrom to bound a period.  |
| `format` | string |  | Desired response format. Set text only when you want plain text rather than the default JSON structures.  |
| `region` | string |  | Region filter, for example 'ca' or 'canada' for Canadian content. Set it when the caller scopes the question to a market.  |
| `topics` | string |  | Comma-separated words or phrases matched against title, tags and body in that order of priority. Use it when the caller asks about a subject rather than a company.  |
| `authors` | string |  | Comma-separated distributing wires, spelled as Benzinga does: PRNewswire, Globe Newswire, Business Wire, ACCESS Newswire, Newsfile. Set it to restrict to one wire.  |
| `tickers` | string |  | Comma-separated ticker symbols, maximum 50. Set this whenever the caller names a company.  |
| `dateFrom` | string |  | Earliest publication date, yyyy-mm-dd. Set it whenever the caller asks about a period rather than a single day.  |
| `pageSize` | number |  | Number of releases returned, maximum 100. Raise it when you want a full day of a company's releases in one call.  |
| `importance` | string |  | Importance level of the release. Set high when the caller only wants the market-moving releases.  |
| `updatedSince` | number |  | Unix timestamp in UTC; set it to your last sync time to pull only releases updated since then.  |
| `displayOutput` | string |  | How much of each release to return: headline only, abstract (headline plus teaser) or full body text. Set full only when you need to quote the release.  |
| `primaryTickers` | string |  | Comma-separated primary ticker symbols. Use it instead of tickers when you want only releases whose primary subject is that company.  |
| `publishedSince` | number |  | Unix timestamp in UTC; set it to pull and sort by releases published since that moment.  |
| `topic_group_by` | string |  | Logical operator for the topics query. Set and when every topic must appear, or leave as or to match any.  |

## Details

This API returns company press releases distributed through major commercial newswires, including PRNewswire, Business Wire, and Globe Newswire. It accepts optional filters such as stock tickers, ISINs, publication date ranges, specific newswires, and search topics. Results are sorted newest first by default.

### Use cases

- Extracting official transaction terms and milestone payments directly from company acquisition or licensing announcements.
- Streaming wire press releases for a specific list of stock tickers or ISINs.
- Tracking class-action lawsuit deadlines and legal notices filed across distribution wires.
- Auditing all corporate communications released on a single day or defined date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/news-press-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset, limited to 0-100000. Increase it to page past the first batch rather than widening the date range. |
| `pageSize` | number | No | Number of releases returned, maximum 100. Raise it when you want a full day of a company's releases in one call. |
| `displayOutput` | string | No | How much of each release to return: headline only, abstract (headline plus teaser) or full body text. Set full only when you need to quote the release. |
| `date` | string | No | A single day to query, yyyy-mm-dd. Use it instead of dateFrom and dateTo when the caller names one date. |
| `dateFrom` | string | No | Earliest publication date, yyyy-mm-dd. Set it whenever the caller asks about a period rather than a single day. |
| `dateTo` | string | No | Latest publication date, yyyy-mm-dd. Pair it with dateFrom to bound a period. |
| `updatedSince` | number | No | Unix timestamp in UTC; set it to your last sync time to pull only releases updated since then. |
| `publishedSince` | number | No | Unix timestamp in UTC; set it to pull and sort by releases published since that moment. |
| `sort` | string | No | Sort order as field:direction. Use created:asc to read a period forwards, or updated:desc when tracking edits. |
| `isin` | string | No | Comma-separated ISINs, maximum 50. Use it when the caller identifies companies by ISIN rather than ticker. |
| `cusips` | string | No | Comma-separated CUSIPs, maximum 50; requires a license agreement. Use only when the caller supplies CUSIPs. |
| `tickers` | string | No | Comma-separated ticker symbols, maximum 50. Set this whenever the caller names a company. |
| `primaryTickers` | string | No | Comma-separated primary ticker symbols. Use it instead of tickers when you want only releases whose primary subject is that company. |
| `topics` | string | No | Comma-separated words or phrases matched against title, tags and body in that order of priority. Use it when the caller asks about a subject rather than a company. |
| `topic_group_by` | string | No | Logical operator for the topics query. Set and when every topic must appear, or leave as or to match any. |
| `authors` | string | No | Comma-separated distributing wires, spelled as Benzinga does: PRNewswire, Globe Newswire, Business Wire, ACCESS Newswire, Newsfile. Set it to restrict to one wire. |
| `format` | string | No | Desired response format. Set text only when you want plain text rather than the default JSON structures. |
| `importance` | string | No | Importance level of the release. Set high when the caller only wants the market-moving releases. |
| `region` | string | No | Region filter, for example 'ca' or 'canada' for Canadian content. Set it when the caller scopes the question to a market. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "author": "PRNewswire",
    "body": "",
    "channels": [
      {
        "name": "Press Releases"
      }
    ],
    "created": "Sun, 13 Dec 2026 17:18:00 -0400",
    "id": 64105470,
    "image": [],
    "importance_rank": 1,
    "stocks": [],
    "tags": [
      {
        "name": "Obituary"
      }
    ],
    "teaser": "",
    "title": "A statement on the passing of the Right Honourable Paul Martin",
    "updated": "Sun, 13 Dec 2026 17:18:41 -0400",
    "url": "https://www.benzinga.com/pressreleases/26/12/n64105470/statement-passing-right-honourable-paul-martin"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].id` | Unique integer identifier for the press release. |
| `[].author` | Commercial wire service that distributed the announcement, such as PRNewswire or Newsfile. |
| `[].title` | Headline of the press release. |
| `[].body` | Full text of the release, which is empty by default unless displayOutput is set to full. |
| `[].created` | Publication timestamp formatted as an RFC 2822 string with timezone offset. |
| `[].updated` | Last edit timestamp formatted as an RFC 2822 string with timezone offset. |
| `[].stocks[].name` | Ticker symbol of an equity tagged in the release. |
| `[].stocks[].exchange` | Stock exchange where the tagged company's shares are traded. |
| `[].stocks[].gics_code` | Eight-digit Global Industry Classification Standard code for the company. |
| `[].tags[].name` | Descriptive topic or industry label assigned to the release. |

### Notes

- Set displayOutput to 'full' or 'abstract' to populate the body or teaser fields; default requests return headlines and metadata with empty text fields.
- Supports pagination with page (up to 100000) and pageSize (up to 100 items per request).
- Filter dates using single days (date in yyyy-mm-dd), ranges (dateFrom and dateTo), or UTC Unix timestamps (publishedSince and updatedSince).
- For editorial journalism and wider news coverage, use [benzinga/news-search](/apis/benzinga/news-search); for concise explanations of price movements, use [benzinga/news-wiims](/apis/benzinga/news-wiims).
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/news-press-releases.json`](../../../catalog/models/benzinga/news-press-releases.json) · Store page: https://www.sandbase.ai/model/benzinga/news-press-releases
