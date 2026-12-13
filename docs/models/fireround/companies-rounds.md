# Fireround Companies Rounds API: pricing, parameters and code examples

`fireround/companies-rounds` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Every funding round Fireround holds for one recently funded startup, as full round records, newest first: each with amount, valuation, investors, certainty, the sentence that states it and its sources.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/companies-rounds", "company": "supabase.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/companies-rounds', {'company': 'supabase.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/companies-rounds", {
  "company": "supabase.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/companies-rounds", sandbase.Params{
	"company": "supabase.com",
})
```

Same call via the path form: `POST /v1/api/fireround/companies-rounds` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Rounds per page, 1 to 50. Defaults to 20. Each round is a full record of about 1,500 characters, so read more with `cursor` rather than a larger page.  |
| `cursor` | string |  | The `next_cursor` of the previous page, to read the next one under the same filters.  |
| `company` | string | yes | The company's domain (`supabase.com`, a URL works too) or its name. The domain is exact; a name matches the company's own name.  |
| `certainty` | string |  | Only rounds of this certainty: announced (closed on the record), reported (said to have closed by a publisher citing unnamed sources), expected (still being raised), unconfirmed. Absent means every certainty but…  |

## Details

One page of rounds under `data`, with `next_cursor` beside it (null on the last page). When a name matched nothing, `did_you_mean` lists up to three near names (`id`, `name`) to retry with. Each round is what Fireround checked: the company, stage, money, valuation when stated, date, certainty, investors, the sentence that states it and the pages it was read from.

### When to use

Every funding round Fireround holds for one recently funded startup, as full round records, newest first: each with amount, valuation, investors, certainty, the sentence that states it and its sources. Use when you need the evidence and sources behind a company's rounds; for an overview of its funding (total raised, investors) use companies/profile. Coverage limit: Fireround tracks rounds announced from 2026 onward. It holds a few thousand companies, most of them startups that raised in 2026, and earlier rounds only for some of those. Most companies, and most rounds before 2026, are not on record, so a lookup of an arbitrary company's full funding history, its pre-2026 rounds, an investor's whole portfolio or acquisitions usually returns nothing here; use a company-data provider with historical funding coverage for those.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/companies-rounds" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "supabase.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The company's domain (`supabase.com`, a URL works too) or its name. The domain is exact; a name matches the company's own name. |
| `certainty` | string | No | Only rounds of this certainty: announced (closed on the record), reported (said to have closed by a publisher citing unnamed sources), expected (still being raised), unconfirmed. Absent means every certainty but unconfirmed. |
| `limit` | number | No | Rounds per page, 1 to 50. Defaults to 20. Each round is a full record of about 1,500 characters, so read more with `cursor` rather than a larger page. |
| `cursor` | string | No | The `next_cursor` of the previous page, to read the next one under the same filters. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "amount": {
        "as_written": "US$150 million",
        "currency": "USD",
        "usd_millions": 150
      },
      "announced_on": "2026-10-02",
      "certainty": "announced",
      "company": {
        "description": "a leader in agentic infrastructure and open source Postgres development platform",
        "domain": "supabase.com",
        "headquarters": "San Francisco",
        "name": "Supabase",
        "sector": "ai infrastructure",
        "website": "https://supabase.com"
      },
      "date_precision": "day",
      "earlier_round": false,
      "evidence": "Supabase, a San Francisco, CA-based provider of an agentic infrastructure and open source Postgres development platform, raised $150M in funding.",
      "id": "supabase:other:2026-10-05",
      "is_extension": false,
      "lead_investors": [
        "GIC"
      ],
      "other_investors": [
        "CapitalG"
      ],
      "previous_rounds": [
        {
          "amount": {
            "as_written": "$500 million",
            "usd_millions": 500
          },
          "announced_on": "2026-06-04",
          "id": "supabase:series_d_plus:2026-06-04",
          "lead_investors": [
            "GIC"
          ],
          "stage": "series_d_plus",
          "stage_as_written": "Series F",
          "url": "https://supabase.com/blog/supabase-series-f"
        }
      ],
      "primary_source": {
        "kind": "wire",
        "url": "https://www.prnewswire.com/news-releases/supabase-announces-150m-in-new-funding-and-turso-acquisition-302896752.html"
      },
      "provisional": false,
      "source_count": 20,
      "sources": [
        {
          "published": "2026-10-02",
          "publisher": "prnewswire.com",
          "title": "Supabase Announces $150M in New Funding and Turso Acquisition",
          "url": "https://www.prnewswire.com/news-releases/supabase-announces-150m-in-new-funding-and-turso-acquisition-302896752.html"
        }
      ],
      "stage": "growth",
      "stage_as_written": "growth equity",
      "total_as_written": null,
      "trending": null,
      "url": "https://fireround.dev/companies/supabase",
      "valuation": "US$10.65 billion",
      "valuation_disclosed": true,
      "verified": true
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
Machine-readable: [`catalog/models/fireround/companies-rounds.json`](../../../catalog/models/fireround/companies-rounds.json) · Store page: https://www.sandbase.ai/model/fireround/companies-rounds
