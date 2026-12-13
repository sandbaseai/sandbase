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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "universal-quantum:series_a:2026-10-08",
      "url": "https://fireround.dev/companies/universal-quantum",
      "company": {
        "name": "Universal Quantum",
        "domain": "universalquantum.com",
        "website": "https://universalquantum.com",
        "description": "a British startup seeking to build a working quantum computer",
        "sector": "quantum",
        "headquarters": "Haywards Heath, Sussex"
      },
      "stage": "series_a",
      "stage_as_written": "Series A",
      "amount": {
        "usd_millions": 100,
        "as_written": "over $100 million",
        "currency": "USD"
      },
      "valuation": null,
      "valuation_disclosed": null,
      "total_as_written": null,
      "announced_on": "2026-10-08",
      "date_precision": "day",
      "certainty": "announced",
      "verified": true,
      "provisional": false,
      "earlier_round": false,
      "is_extension": false,
      "lead_investors": [
        "DCVC"
      ],
      "other_investors": [
        "Integral GlobalTech Partners"
      ],
      "evidence": "A British startup seeking to build a working quantum computer has raised $100 million from a range of investors, including a Singapore government fund and Ro...",
      "primary_source": {
        "url": "https://universalquantum.com/knowledge-hub/universal-quantum-raises-over-100m-series-a-to-scale-quantum-computing-globally",
        "kind": "company"
      },
      "sources": [
        {
          "url": "https://universalquantum.com/knowledge-hub/universal-quantum-raises-over-100m-series-a-to-scale-quantum-computing-globally",
          "title": "Universal Quantum raises over $100m Series A to scale quantum computing globally",
          "publisher": "universalquantum.com",
          "published": "2026-10-08"
        }
      ],
      "source_count": 16,
      "trending": {
        "rank": 1,
        "people_on_x": 0,
        "outlets": 15,
        "hn_points": 0
      },
      "previous_rounds": [
        {
          "id": "universal-quantum:other:2020-06-14",
          "stage": "other",
          "stage_as_written": "early-stage funding round",
          "amount": {
            "usd_millions": 4.5,
            "as_written": "$4.5 million"
          },
          "announced_on": "2020-06-14",
          "lead_investors": [],
          "url": "https://venturebeat.com/business/universal-quantum-raises-4-5-million-to-build-a-large-scale-quantum-computer"
        }
      ]
    }
  ],
  "next_cursor": "trend:2"
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/rounds-trending.json`](../../../catalog/models/fireround/rounds-trending.json) · Store page: https://www.sandbase.ai/model/fireround/rounds-trending
