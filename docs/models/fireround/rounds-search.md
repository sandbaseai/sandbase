# Fireround Rounds Search API: pricing, parameters and code examples

`fireround/rounds-search` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search startup funding rounds: the latest rounds, the biggest rounds, and rounds by stage, sector, investor, date or size across venture capital (VC funding) of private companies, pre-seed to growth.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/rounds-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/rounds-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/rounds-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/rounds-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fireround/rounds-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Free text over company names, descriptions and investor names, for example `Sequoia` or `vector database`.  |
| `sort` | string |  | amount: announced rounds first, then reported and expected (with provisional rounds) as one group; each group largest first, undisclosed amounts last. So a large reported round can sit below every announced one: for…  |
| `limit` | number |  | Rounds per page, 1 to 50. Defaults to 20. Each round is a full record of about 1,500 characters, so read more with `cursor` rather than a larger page.  |
| `since` | string |  | Rounds announced on or after this day: a date (YYYY-MM-DD), a month (YYYY-MM, from its first day), today, yesterday, or a number of days back such as 7d or 30d. A date window also lists companies' earlier rounds…  |
| `stage` | string |  | Comma-separated stages, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other, or the words for them. For example…  |
| `cursor` | string |  | The `next_cursor` of the previous page, to read the next one under the same filters.  |
| `sector` | string |  | The company's sector, as fireround classifies it: ai, ai infrastructure, developer tools, data and analytics, cybersecurity, enterprise software, fintech, payments, insurtech, crypto, healthtech, biotech, medtech,…  |
| `min_usd` | number |  | Rounds of at least this many million US dollars.  |
| `certainty` | string |  | Only rounds of this certainty: announced (closed on the record), reported (said to have closed by a publisher citing unnamed sources), expected (still being raised), unconfirmed. Absent means every certainty but…  |

## Details

This endpoint searches venture capital and startup funding rounds announced from 2026 onward, returning paginated round details, company information, valuations, and verified sources. Requests accept optional filters for keywords, announcement dates, stages, certainty levels, sectors, and minimum dollar amounts.

### Use cases

- List recent Series A funding rounds in fintech announced over the past 30 days.
- Track all public and reported funding activity associated with a specific venture capital firm.
- Extract source articles and direct evidence quotes confirming recent startup investment announcements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/rounds-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Free text over company names, descriptions and investor names, for example `Sequoia` or `vector database`. |
| `since` | string | No | Rounds announced on or after this day: a date (YYYY-MM-DD), a month (YYYY-MM, from its first day), today, yesterday, or a number of days back such as 7d or 30d. A date window also lists companies' earlier rounds (`history: true`). |
| `stage` | string | No | Comma-separated stages, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other, or the words for them. For example `series_a,series_b` or `Series A`. |
| `certainty` | string | No | Only rounds of this certainty: announced (closed on the record), reported (said to have closed by a publisher citing unnamed sources), expected (still being raised), unconfirmed. Absent means every certainty but unconfirmed. |
| `sector` | string | No | The company's sector, as fireround classifies it: ai, ai infrastructure, developer tools, data and analytics, cybersecurity, enterprise software, fintech, payments, insurtech, crypto, healthtech, biotech, medtech, climate, energy, mobility, robotics, hardware, semiconductors, quantum, space, defense, consumer, ecommerce, marketplace, media and gaming, edtech, hr tech, legal tech, proptech, logistics, agtech and food, manufacturing, other. Case and dashes don't matter and common other names work (`ai-infra`, `healthcare`, `dev tools`). A broad sector takes in its narrower ones, so one call covers them: `ai` includes ai infrastructure; `fintech` includes payments, insurtech and crypto; `climate` includes energy. The narrower word alone reads only that sector. |
| `min_usd` | number | No | Rounds of at least this many million US dollars. |
| `sort` | string | No | amount: announced rounds first, then reported and expected (with provisional rounds) as one group; each group largest first, undisclosed amounts last. So a large reported round can sit below every announced one: for the biggest rounds of any certainty, read every page or filter by certainty. Absent is newest announced first. |
| `limit` | number | No | Rounds per page, 1 to 50. Defaults to 20. Each round is a full record of about 1,500 characters, so read more with `cursor` rather than a larger page. |
| `cursor` | string | No | The `next_cursor` of the previous page, to read the next one under the same filters. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "amount": {
        "as_written": "$1.23 million",
        "currency": "USD",
        "usd_millions": 1.23
      },
      "announced_on": "2026-12-12",
      "certainty": "announced",
      "company": {
        "description": "a consumer brand",
        "domain": null,
        "headquarters": "Charleston, SC, United States",
        "name": "Proud Mary Coffee",
        "sector": "consumer",
        "website": null
      },
      "date_precision": "week",
      "earlier_round": false,
      "evidence": "...including Proud Mary Coffee, which raised $1.23 million, filling its full offering...",
      "id": "proud-mary-coffee:other:2026-12-12",
      "is_extension": false,
      "lead_investors": [],
      "other_investors": [],
      "previous_rounds": [],
      "primary_source": {
        "kind": "wire",
        "url": "https://www.einpresswire.com/article/962160310/maverick-brands-launches-maverick-ai-the-first-demand-engine-for-consumer-brands-poised-to-scale-in-2027"
      },
      "provisional": true,
      "source_count": 4,
      "sources": [
        {
          "published": "2026-12-12",
          "publisher": "einpresswire.com",
          "title": "Maverick Brands Launches Maverick AI, the First Demand Engine for Consumer Brands, Poised to Scale in 2027",
          "url": "https://www.einpresswire.com/article/962160310/maverick-brands-launches-maverick-ai-the-first-demand-engine-for-consumer-brands-poised-to-scale-in-2027"
        }
      ],
      "stage": "other",
      "stage_as_written": "Regulation Crowdfunding raise",
      "total_as_written": null,
      "trending": {
        "hn_points": 0,
        "outlets": 4,
        "people_on_x": 0,
        "rank": 7
      },
      "url": "https://fireround.dev/companies/proud-mary-coffee",
      "valuation": null,
      "valuation_disclosed": null,
      "verified": false
    }
  ],
  "next_cursor": "2026-12-10|logicorigin:pre_seed:2026-12-10"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | The unique identifier string for the funding round, formatted as company slug, stage, and announcement date. |
| `data[].announced_on` | The round's announcement date formatted as YYYY-MM-DD. |
| `data[].certainty` | The verification status of the round, such as announced, reported, or expected. |
| `data[].stage` | The normalized funding stage classification, such as seed, series_a, or other. |
| `data[].amount.usd_millions` | The funding amount normalized into millions of US dollars. |
| `data[].company.name` | The legal or common trade name of the funded company. |
| `data[].evidence` | The specific excerpt extracted from source coverage documenting the round details. |
| `data[].sources[].url` | The web address of an article or press release reporting the transaction. |
| `next_cursor` | The pagination token to supply in the cursor parameter for fetching the next page, or null on the final page. |

### Notes

- Coverage is restricted to funding rounds announced from 2026 onward; pre-2026 historical funding is generally not included.
- Pagination is handled via cursor using the value returned in next_cursor, with page sizes configured between 1 and 50 using limit.
- Broad sector queries automatically encompass narrower subsectors, such as ai returning results tagged as ai infrastructure.
- To view active rounds generating media discussion rather than querying by criteria, see [fireround/rounds-trending](/apis/fireround/rounds-trending).
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/rounds-search.json`](../../../catalog/models/fireround/rounds-search.json) · Store page: https://www.sandbase.ai/model/fireround/rounds-search
