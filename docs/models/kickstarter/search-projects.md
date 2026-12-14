# Kickstarter Search Projects API: pricing, parameters and code examples

`kickstarter/search-projects` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover projects before fetching one with get_project.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/search-projects"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kickstarter/search-projects', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kickstarter/search-projects", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kickstarter/search-projects", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/kickstarter/search-projects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Browse a tag collection (/discover/tags/{tag}, e.g. `witchstarter`, `make-100`; slugs from list_categories.tags). Combines with `sort` and `page` only. Pattern: ^[a-z0-9][a-z0-9-]{0,80}$.  |
| `goal` | number |  | Goal bucket 0..5 as on the discover page (0 = under $1,000 ... 5 = over $100,000).  |
| `page` | number |  | 1-based page; 12 cards per page. Kickstarter answers 404 past roughly page 200.  |
| `seed` | number |  | Shuffle seed returned by a previous page; keeps `magic` order stable while paginating.  |
| `sort` | string |  | Kickstarter sort. `magic` is a seeded shuffle: pass the returned `seed` (or `cursor`) to keep the order across pages.  |
| `term` | string |  | Free-text search term.  |
| `state` | string |  | Limit to live campaigns or to successfully funded ones. Omit for Kickstarter's default mix.  |
| `cursor` | string |  | `next_cursor` from a previous page (`seed:page`). Mutually exclusive with `page` and `seed`. Pattern: ^[0-9]{1,12}:[0-9]{1,3}$.  |
| `raised` | number |  | Funding bucket: 0 = under 75% funded, 1 = 75%-100%, 2 = over 100%.  |
| `woe_id` | number |  | Location WOE id from search_locations (e.g. 2357536 = Austin, TX).  |
| `category_id` | number |  | Numeric category id from list_categories or a card's `category.id` (e.g. 34 = Tabletop Games, 12 = Games).  |
| `recommended` | boolean |  | Only projects Kickstarter marks as recommended.  |
| `staff_picks` | boolean |  | Only "Projects We Love".  |

## Details

Search or browse Kickstarter projects through the public discover catalogue (GET /discover/advanced?format=json, or /discover/tags/{tag}?format=json when `tag` is given): free text, category, location (woe_id), state, staff picks, funding and goal buckets, six sorts; 12 project cards per page with funding progress (goal, pledged, percent_funded, backers_count, deadline), creator, category and location. `magic` sort is a seeded shuffle: the first page returns `seed`, pass it (or `next_cursor`) to keep pages consistent. An unknown term yields `total_hits: 0` and an empty `projects` array.

### When to use

Discover projects before fetching one with get_project. Use list_categories for category ids and search_locations for woe_ids.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/search-projects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | number | No | Numeric category id from list_categories or a card's `category.id` (e.g. 34 = Tabletop Games, 12 = Games). |
| `cursor` | string | No | `next_cursor` from a previous page (`seed:page`). Mutually exclusive with `page` and `seed`. Pattern: ^[0-9]{1,12}:[0-9]{1,3}$. |
| `goal` | number | No | Goal bucket 0..5 as on the discover page (0 = under $1,000 ... 5 = over $100,000). |
| `page` | number | No | 1-based page; 12 cards per page. Kickstarter answers 404 past roughly page 200. |
| `raised` | number | No | Funding bucket: 0 = under 75% funded, 1 = 75%-100%, 2 = over 100%. |
| `recommended` | boolean | No | Only projects Kickstarter marks as recommended. |
| `seed` | number | No | Shuffle seed returned by a previous page; keeps `magic` order stable while paginating. |
| `sort` | string | No | Kickstarter sort. `magic` is a seeded shuffle: pass the returned `seed` (or `cursor`) to keep the order across pages. |
| `staff_picks` | boolean | No | Only "Projects We Love". |
| `state` | string | No | Limit to live campaigns or to successfully funded ones. Omit for Kickstarter's default mix. |
| `tag` | string | No | Browse a tag collection (/discover/tags/{tag}, e.g. `witchstarter`, `make-100`; slugs from list_categories.tags). Combines with `sort` and `page` only. Pattern: ^[a-z0-9][a-z0-9-]{0,80}$. |
| `term` | string | No | Free-text search term. |
| `woe_id` | number | No | Location WOE id from search_locations (e.g. 2357536 = Austin, TX). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "has_more": true,
  "next_cursor": "2985292:2",
  "next_page": 2,
  "observed_at_ms": 1791175276029,
  "page": 1,
  "projects": [
    {
      "backers_count": 811,
      "blurb": "ORGANISM is a board game of growth, exploration, survival, and reproduction! with simple rules and boundless potential",
      "category": {
        "id": 34,
        "name": "Tabletop Games",
        "parent_id": 12,
        "parent_name": "Games",
        "slug": "games/tabletop games"
      },
      "converted_pledged_amount": 65813,
      "country": "US",
      "country_displayable_name": "the United States",
      "created_at": 1626835169,
      "creator": {
        "id": 129768092,
        "name": "Elephant Laboratories",
        "slug": "elephantlaboratories",
        "url": "https://www.kickstarter.com/profile/elephantlaboratories"
      },
      "currency": "USD",
      "currency_symbol": "$",
      "current_currency": "USD",
      "deadline": 1791294542,
      "deadline_iso": "2026-10-06T13:49:02Z",
      "fx_rate": 1,
      "goal": 35000,
      "id": 1075851628,
      "is_in_post_campaign_pledging_phase": false,
      "is_launched": true,
      "launched_at": 1788875342,
      "launched_at_iso": "2026-09-08T13:49:02Z",
      "location": {
        "country": "US",
        "discover_url": "https://www.kickstarter.com/discover/places/olympia-wa",
        "displayable_name": "Olympia, WA",
        "expanded_country": "United States",
        "id": 2465478,
        "is_root": false,
        "localized_name": "Olympia",
        "name": "Olympia",
        "short_name": "Olympia, WA",
        "slug": "olympia-wa",
        "state": "WA",
        "type": "Town"
      },
      "name": "ORGANISM",
      "percent_funded": 188.03714285714287,
      "photo_url": "https://i.kickstarter.com/assets/055/040/885/6c4ff880aa4193dc9c4e761513ae1301_original.png?anim=false&fit=cover&gravity=auto&height=315&origin=ugc&q=92&v=178...",
      "pledged": 65813,
      "prelaunch_activated": true,
      "rewards_url": "https://www.kickstarter.com/projects/elephantlaboratories/organism/rewards",
      "slug": "organism",
      "spotlight": false,
      "staff_pick": false,
      "state": "live",
      "state_changed_at": 1788875346,
      "static_usd_rate": 1,
      "url": "https://www.kickstarter.com/projects/elephantlaboratories/organism",
      "usd_pledged": 65813,
      "video_url": "https://v2.kickstarter.com/1791122441-gPzGF1QZpk%2BX6iC39zW5z%2BwRE1yaCC0f6BJ24%2FuDnW8%3D/projects/4212229/video-1457389-h264_high.mp4"
    }
  ],
  "query": {
    "category_id": null,
    "goal": null,
    "page": 1,
    "raised": null,
    "recommended": null,
    "sort": "end_date",
    "staff_picks": null,
    "state": "live",
    "tag": null,
    "term": "board game",
    "woe_id": null
  },
  "ref_tag": "discovery_ending_soon",
  "request_url": "https://www.kickstarter.com/discover/advanced?term=board+game&state=live&sort=end_date&page=1&format=json",
  "search_url": "/discover?page=1&sort=end_date&term=board+game",
  "seed": 2985292,
  "term_categories": [
    {
      "id": 270,
      "name": "Gaming Hardware"
    }
  ],
  "total_hits": 39
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/search-projects.json`](../../../catalog/models/kickstarter/search-projects.json) · Store page: https://www.sandbase.ai/model/kickstarter/search-projects
