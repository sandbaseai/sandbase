# Fireround Rounds Search API: pricing, parameters and code examples

`fireround/rounds-search` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search startup funding rounds: the latest rounds, the biggest rounds, and rounds by stage, sector, investor, date or size across venture capital (VC funding) of private companies, pre-seed to growth.

## Pricing

- **$0.01 per call** (USD)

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

One page of rounds under `data`, with `next_cursor` beside it (null on the last page). When a name matched nothing, `did_you_mean` lists up to three near names (`id`, `name`) to retry with. Each round is what Fireround checked: the company, stage, money, valuation when stated, date, certainty, investors, the sentence that states it and the pages it was read from.

### When to use

Search startup funding rounds: the latest rounds, the biggest rounds, and rounds by stage, sector, investor, date or size across venture capital (VC funding) of private companies, pre-seed to growth. Who raised money in AI infrastructure this week, who raised a Series A in fintech this week, the largest AI rounds since a date, every round a named fund led or joined. Each funding round carries the company, amount, valuation when stated, lead and other investors, and its sources, so one call answers for many companies' rounds, investors and valuations. Coverage limit: Fireround tracks rounds announced from 2026 onward. It holds a few thousand companies, most of them startups that raised in 2026, and earlier rounds only for some of those. Most companies, and most rounds before 2026, are not on record, so a lookup of an arbitrary company's full funding history, its pre-2026 rounds, an investor's whole portfolio or acquisitions usually returns nothing here; use a company-data provider with historical funding coverage for those.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "firecrawl:series_b:2026-09-22",
      "url": "https://fireround.dev/companies/firecrawl.dev",
      "company": {
        "name": "Firecrawl",
        "domain": "firecrawl.dev",
        "website": "http://www.firecrawl.dev/",
        "description": "Web Data API for AI Agents",
        "sector": "ai",
        "headquarters": "San Francisco, CA"
      },
      "stage": "series_b",
      "stage_as_written": "Series B",
      "amount": {
        "usd_millions": 75,
        "as_written": "$75M",
        "currency": "USD"
      },
      "valuation": null,
      "valuation_disclosed": false,
      "total_as_written": "approximately $90 million",
      "announced_on": "2026-09-22",
      "date_precision": "day",
      "certainty": "announced",
      "verified": true,
      "provisional": false,
      "earlier_round": false,
      "is_extension": false,
      "lead_investors": [
        "Smash Capital"
      ],
      "other_investors": [
        "Altos Ventures"
      ],
      "evidence": "Firecrawl raised a $75M Series B and launched Alexandria, a curated data library built for AI agents to search instead of the open web.",
      "primary_source": {
        "url": "https://www.firecrawl.dev/blog/introducing-alexandria-series-b",
        "kind": "company"
      },
      "sources": [
        {
          "url": "https://www.firecrawl.dev/blog/introducing-alexandria-series-b",
          "title": "Introducing Alexandria and our $75M Series B",
          "publisher": "firecrawl.dev",
          "published": null
        }
      ],
      "source_count": 23,
      "trending": null,
      "previous_rounds": [
        {
          "id": "firecrawl:series_a:2025-08-19",
          "stage": "series_a",
          "stage_as_written": "Series A",
          "amount": {
            "usd_millions": 14.5,
            "as_written": "$14.5 million"
          },
          "announced_on": "2025-08-19",
          "lead_investors": [
            "Nexus Venture Partners"
          ],
          "url": "https://www.firecrawl.dev/blog/firecrawl-v2-series-a-announcement"
        }
      ]
    }
  ],
  "next_cursor": null
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/rounds-search.json`](../../../catalog/models/fireround/rounds-search.json) · Store page: https://www.sandbase.ai/model/fireround/rounds-search
