# Fireround Rounds Trending API: pricing, parameters and code examples

`fireround/rounds-trending` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

The funding rounds first seen in the last three days that are being discussed most, ranked by distinct people posting about them on X, press outlets covering them, and Hacker News points.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/rounds-trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/rounds-trending', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/rounds-trending", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/rounds-trending", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fireround/rounds-trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Rounds per page, 1 to 50. Defaults to 20. Each round is a full record of about 1,500 characters, so read more with `cursor` rather than a larger page.  |
| `stage` | string |  | Comma-separated stages, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other, or the words for them. For example…  |
| `cursor` | string |  | The `next_cursor` of the previous page, to read the next one under the same filters.  |
| `sector` | string |  | The company's sector, as fireround classifies it: ai, ai infrastructure, developer tools, data and analytics, cybersecurity, enterprise software, fintech, payments, insurtech, crypto, healthtech, biotech, medtech,…  |
| `certainty` | string |  | Only rounds of this certainty: announced (closed on the record), reported (said to have closed by a publisher citing unnamed sources), expected (still being raised), unconfirmed. Absent means every certainty but…  |

## Details

One page of rounds under `data`, with `next_cursor` beside it (null on the last page). When a name matched nothing, `did_you_mean` lists up to three near names (`id`, `name`) to retry with. Each round is what Fireround checked: the company, stage, money, valuation when stated, date, certainty, investors, the sentence that states it and the pages it was read from.

### When to use

The funding rounds first seen in the last three days that are being discussed most, ranked by distinct people posting about them on X, press outlets covering them, and Hacker News points. Each row's `trending` carries rank, people_on_x, outlets and hn_points.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/rounds-trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `stage` | string | No | Comma-separated stages, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other, or the words for them. For example `series_a,series_b` or `Series A`. |
| `certainty` | string | No | Only rounds of this certainty: announced (closed on the record), reported (said to have closed by a publisher citing unnamed sources), expected (still being raised), unconfirmed. Absent means every certainty but unconfirmed. |
| `sector` | string | No | The company's sector, as fireround classifies it: ai, ai infrastructure, developer tools, data and analytics, cybersecurity, enterprise software, fintech, payments, insurtech, crypto, healthtech, biotech, medtech, climate, energy, mobility, robotics, hardware, semiconductors, quantum, space, defense, consumer, ecommerce, marketplace, media and gaming, edtech, hr tech, legal tech, proptech, logistics, agtech and food, manufacturing, other. Case and dashes don't matter and common other names work (`ai-infra`, `healthcare`, `dev tools`). A broad sector takes in its narrower ones, so one call covers them: `ai` includes ai infrastructure; `fintech` includes payments, insurtech and crypto; `climate` includes energy. The narrower word alone reads only that sector. |
| `limit` | number | No | Rounds per page, 1 to 50. Defaults to 20. Each round is a full record of about 1,500 characters, so read more with `cursor` rather than a larger page. |
| `cursor` | string | No | The `next_cursor` of the previous page, to read the next one under the same filters. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "amount": {
        "as_written": "$320M",
        "currency": "USD",
        "usd_millions": 320
      },
      "announced_on": "2026-12-10",
      "certainty": "announced",
      "company": {
        "description": "a hardware company that builds data center cooling technology",
        "domain": "karmanindustries.com",
        "headquarters": "Torrance, California",
        "name": "Karman Industries",
        "sector": "energy",
        "website": "https://karmanindustries.com"
      },
      "date_precision": "day",
      "earlier_round": false,
      "evidence": "Heat pump startup Karman Industries on Friday said it had raised $320 million at a $1.6 billion post-money valuation on the back of a pivot from industrial h...",
      "id": "karman-industries:series_b:2026-12-12:identity:google.com",
      "is_extension": false,
      "lead_investors": [
        "Interlagos"
      ],
      "other_investors": [
        "Jane Street"
      ],
      "previous_rounds": [],
      "primary_source": {
        "kind": "wire",
        "url": "https://www.globenewswire.com/news-release/2026/12/11/3419919/0/en/karman-industries-raises-320-million-to-build-modern-thermal-and-power-infrastructure-with..."
      },
      "provisional": true,
      "source_count": 260,
      "sources": [
        {
          "published": "2026-12-11",
          "publisher": "globenewswire.com",
          "title": "Karman Industries Raises $320 Million to Build Modern Thermal and Power Infrastructure with over 3GW of Data Center Demand",
          "url": "https://www.globenewswire.com/news-release/2026/12/11/3419919/0/en/karman-industries-raises-320-million-to-build-modern-thermal-and-power-infrastructure-with..."
        }
      ],
      "stage": "series_b",
      "stage_as_written": "Series B",
      "total_as_written": "320.0M USD",
      "trending": {
        "hn_points": 0,
        "outlets": 49,
        "people_on_x": 4,
        "rank": 1
      },
      "url": "https://fireround.dev/companies/karman-industries",
      "valuation": null,
      "valuation_disclosed": null,
      "verified": false
    }
  ],
  "next_cursor": "trend:20"
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/rounds-trending.json`](../../../catalog/models/fireround/rounds-trending.json) · Store page: https://www.sandbase.ai/model/fireround/rounds-trending
