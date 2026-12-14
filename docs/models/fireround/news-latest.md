# Fireround News Latest API: pricing, parameters and code examples

`fireround/news-latest` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The latest startup funding news: articles from press and newswires about the rounds Fireround tracks, newest first, each with its publisher, date, and the rounds it reports (company, amount, stage, lead investors).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/news-latest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/news-latest', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/news-latest", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/news-latest", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fireround/news-latest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | A company name or a word in the headline.  |
| `limit` | number |  | Articles per page, 1 to 100. Defaults to 20.  |
| `since` | string |  | Articles published on or after this day: a date (YYYY-MM-DD), a month (YYYY-MM, from its first day), today, yesterday, or a number of days back such as 7d or 30d.  |
| `cursor` | string |  | The `next_cursor` of the previous page, to read the next one under the same filters.  |
| `sector` | string |  | Only articles about rounds of companies in this sector, for example `ai` or `fintech`.  |
| `company` | string |  | Only articles about one company's rounds, its earlier rounds included: its id from companies/search, its domain (a URL works too) or its name slug, for example `supabase.com`. Use it rather than q for one company's…  |

## Details

Returns a paginated list of recent press articles and newswire coverage tracking startup funding rounds, ordered newest first. It takes optional filters for publication timeframes, industry sectors, company identifiers, search terms, and page size.

### Use cases

- Track press coverage and newswire announcements for startup funding rounds published today or this week.
- Monitor recent funding articles related to specific industries like fintech or biotech.
- Retrieve historical and current press mentions of funding rounds for a specific company domain.
- Feed an internal news dashboard with structured round data extracted from press releases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/news-latest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `since` | string | No | Articles published on or after this day: a date (YYYY-MM-DD), a month (YYYY-MM, from its first day), today, yesterday, or a number of days back such as 7d or 30d. |
| `sector` | string | No | Only articles about rounds of companies in this sector, for example `ai` or `fintech`. |
| `company` | string | No | Only articles about one company's rounds, its earlier rounds included: its id from companies/search, its domain (a URL works too) or its name slug, for example `supabase.com`. Use it rather than q for one company's coverage; q matches headline words and can find another company of the same name. |
| `q` | string | No | A company name or a word in the headline. |
| `limit` | number | No | Articles per page, 1 to 100. Defaults to 20. |
| `cursor` | string | No | The `next_cursor` of the previous page, to read the next one under the same filters. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "excerpt": null,
      "published_on": "2026-12-13",
      "publisher": "sesamers.com",
      "rounds": [
        {
          "amount": {
            "as_written": "$90M",
            "usd_millions": 90
          },
          "announced_on": "2026-12-11",
          "certainty": "announced",
          "company": "Priothera",
          "company_domain": "priothera.com",
          "company_url": "https://fireround.dev/companies/priothera",
          "evidence": "Priothera raises $90M Series B to take leukemia drug through Phase 3",
          "lead_investors": [
            "Bioqube Ventures"
          ],
          "sector": "biotech",
          "stage": "series_b",
          "stage_as_written": "Series B"
        }
      ],
      "title": "Priothera raises $90M Series B for its AML drug trial",
      "url": "https://www.sesamers.com/funding/priothera-raises-90m-series-b-leukemia-transplant-drug"
    }
  ],
  "next_cursor": "2026-12-12|https://www.google.com/goto?url=CAESsQEBxCJF17xyMUvz7MjxL3LCsFyVJGiyvdCCce-HRs_MXb8BAXB0yx0zshR2c7i3WaScVaY-Fia-UoV7Nj3CJQDItCBROCz8D-S9v4-DF26QqQ..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].title` | Headline of the published news article. |
| `data[].url` | Direct URL to the full news article or press release. |
| `data[].published_on` | Date the article was published in YYYY-MM-DD format. |
| `data[].publisher` | Domain name of the publication or newswire outlet. |
| `data[].rounds[].company` | Name of the company that raised the funding round mentioned in the article. |
| `data[].rounds[].amount.usd_millions` | Funding amount normalized to millions of US dollars. |
| `data[].rounds[].stage` | Normalized investment stage code, such as series_a or series_b. |
| `data[].rounds[].lead_investors[]` | Names of venture firms or investors identified as leading the round. |
| `data[].rounds[].evidence` | Extracted excerpt from the article text supporting the round details. |
| `next_cursor` | Opaque cursor string to pass into the cursor parameter for the next page, or null on the final page. |

### Notes

- The `since` parameter accepts relative windows such as `7d` or `30d`, shortcuts like `today` and `yesterday`, or calendar formats like `YYYY-MM-DD` and `YYYY-MM`.
- To isolate coverage for a single organization, pass its domain or identifier to `company` rather than using `q`, which matches broad keywords across headlines.
- Pagination is controlled using `limit` (between 1 and 100, default 20) and passing `next_cursor` into `cursor`.
- To look up company identifiers or review full round histories, use [fireround/companies-search](/apis/fireround/companies-search) and [fireround/rounds-search](/apis/fireround/rounds-search).
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/news-latest.json`](../../../catalog/models/fireround/news-latest.json) · Store page: https://www.sandbase.ai/model/fireround/news-latest
