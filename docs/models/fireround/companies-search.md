# Fireround Companies Search API: pricing, parameters and code examples

`fireround/companies-search` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find startups and other venture-backed private companies by sector, stage, location (headquarters city or country), what the company does, or when they last raised, one row per company: which fintech startups in London…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Fireround Companies Search returns a paginated list of venture-backed private companies matching filters like sector, stage, location, and recent funding dates. Each company record provides basic profile details, total funding raised in USD millions, and summary information on its most recent funding round. All search and filter parameters are optional.

### Use cases

- Find seed-stage artificial intelligence companies based in Germany that raised funding recently.
- List fintech startups in London that completed a funding round within the last 30 days.
- Rank consumer-sector companies by total capital raised in descending order.
- Search for companies matching specific keywords across their name, description, domain, and headquarters.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "description": "a consumer brand",
      "domain": null,
      "headquarters": "CHARLESTON, SC, UNITED STATES",
      "id": "kreatures-of-habit",
      "latest_round": {
        "announced_on": "2026-12-12",
        "stage": "other",
        "stage_as_written": "Regulation Crowdfunding raise"
      },
      "name": "Kreatures of Habit",
      "rounds_total": 1,
      "sector": null,
      "total_raised_usd_millions": 0.938,
      "url": "https://fireround.dev/companies/kreatures-of-habit"
    }
  ],
  "next_page": 2,
  "total": 4323
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique slug identifier for the company. |
| `data[].name` | Official registered name of the company. |
| `data[].description` | Text summary explaining what the company does. |
| `data[].domain` | Web domain of the company, or null if unlisted. |
| `data[].headquarters` | City, state or region, and country where the company is headquartered. |
| `data[].sector` | Industry classification assigned to the company, or null if unclassified. |
| `data[].total_raised_usd_millions` | Cumulative funding raised across all recorded rounds, expressed in millions of USD. |
| `data[].rounds_total` | Total count of funding rounds tracked for the company. |
| `data[].latest_round.announced_on` | Announcement date of the company's most recent funding round in YYYY-MM-DD format. |
| `data[].latest_round.stage` | Standardized category for the latest round, such as seed, series_a, or other. |

### Notes

- Pagination is controlled using `page` (starting at 1) and `limit` (between 1 and 100, default 20), with `next_page` returning null on the last page.
- When a company search matches no names, the response includes a `did_you_mean` array containing up to three suggested company IDs and names.
- Coverage is restricted primarily to funding rounds announced from 2026 onward, so historical pre-2026 data is largely unavailable.
- For valuation figures and comprehensive round-by-round histories, query [fireround/companies-profile](/apis/fireround/companies-profile) or [fireround/companies-rounds](/apis/fireround/companies-rounds).
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/companies-search.json`](../../../catalog/models/fireround/companies-search.json) · Store page: https://www.sandbase.ai/model/fireround/companies-search
