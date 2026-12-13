# Fireround Companies Search API: pricing, parameters and code examples

`fireround/companies-search` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find startups and other venture-backed private companies by sector, stage, location (headquarters city or country), what the company does, or when they last raised, one row per company: which fintech startups in London…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/companies-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/companies-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/companies-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/companies-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fireround/companies-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Free text over the company's name, description, sector, domain and headquarters, for example `London` or `payments API`.  |
| `page` | number |  | Page number, from 1.  |
| `sort` | string |  | latest (the newest raise first, the default), raised (the most raised first) or name.  |
| `limit` | number |  | Companies per page, 1 to 100. Defaults to 20.  |
| `since` | string |  | Only companies with a round announced on or after this day: a date (YYYY-MM-DD), a month (YYYY-MM, from its first day), today, yesterday, or a number of days back such as 7d or 30d.  |
| `stage` | string |  | Only companies with a round at one of these stages (comma-separated, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other);…  |
| `sector` | string |  | Only companies in this sector, as fireround classifies it, for example `fintech` or `ai`.  |

## Details

One page of companies under `data`, one row per company, with `total` and `next_page` beside it (null on the last page). When a name matched nothing, `did_you_mean` lists up to three near names (`id`, `name`) to retry with.

### When to use

Find startups and other venture-backed private companies by sector, stage, location (headquarters city or country), what the company does, or when they last raised, one row per company: which fintech startups in London raised this month, the most-funded AI infrastructure companies, seed-stage climate companies in Germany. Each carries its headquarters, sector, what it does, total raised, round count and newest round; use companies/profile for one company's valuation and full funding. Coverage limit: Fireround tracks rounds announced from 2026 onward. It holds a few thousand companies, most of them startups that raised in 2026, and earlier rounds only for some of those. Most companies, and most rounds before 2026, are not on record, so a lookup of an arbitrary company's full funding history, its pre-2026 rounds, an investor's whole portfolio or acquisitions usually returns nothing here; use a company-data provider with historical funding coverage for those.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/companies-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Free text over the company's name, description, sector, domain and headquarters, for example `London` or `payments API`. |
| `sector` | string | No | Only companies in this sector, as fireround classifies it, for example `fintech` or `ai`. |
| `stage` | string | No | Only companies with a round at one of these stages (comma-separated, any of: pre_seed, seed, pre_a, series_a, series_b, series_c, series_d_plus, growth, bridge, debt, grant, convertible, secondary, undisclosed, other); with since, a round at that stage announced on or after that date. |
| `since` | string | No | Only companies with a round announced on or after this day: a date (YYYY-MM-DD), a month (YYYY-MM, from its first day), today, yesterday, or a number of days back such as 7d or 30d. |
| `sort` | string | No | latest (the newest raise first, the default), raised (the most raised first) or name. |
| `page` | number | No | Page number, from 1. |
| `limit` | number | No | Companies per page, 1 to 100. Defaults to 20. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "immix.xyz",
      "name": "IMMIX",
      "domain": "immix.xyz",
      "url": "https://fireround.dev/companies/immix.xyz",
      "description": "a trading firm that helps payment companies exchange stablecoins between currencies",
      "sector": "fintech",
      "headquarters": "London",
      "rounds_total": 1,
      "total_raised_usd_millions": 3.5,
      "latest_round": {
        "stage": "other",
        "stage_as_written": "funding round",
        "announced_on": "2026-10-08"
      }
    }
  ],
  "total": 6,
  "next_page": 2
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/companies-search.json`](../../../catalog/models/fireround/companies-search.json) · Store page: https://www.sandbase.ai/model/fireround/companies-search
