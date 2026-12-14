# Kickstarter Search Projects API: pricing, parameters and code examples

`kickstarter/search-projects` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover projects before fetching one with get_project.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "has_more": true,
  "next_cursor": "2995328:2",
  "next_page": 2,
  "observed_at_ms": 1797196959961,
  "page": 1,
  "projects": [
    {
      "backers_count": 567,
      "blurb": "13 years, thousands of users, millions of miles: a travel backpack and an everyday bag that just don’t stop. Because neither do you.",
      "category": {
        "id": 28,
        "name": "Product Design",
        "parent_id": 7,
        "parent_name": "Design",
        "slug": "design/product design"
      },
      "converted_pledged_amount": 175232,
      "country": "US",
      "country_displayable_name": "the United States",
      "created_at": 1773358175,
      "creator": {
        "id": 1437833258,
        "name": "Minaal",
        "slug": "minaal",
        "url": "https://www.kickstarter.com/profile/minaal"
      },
      "currency": "USD",
      "currency_symbol": "$",
      "current_currency": "USD",
      "deadline": 1797623929,
      "deadline_iso": "2026-12-18T19:58:49Z",
      "fx_rate": 1,
      "goal": 175000,
      "id": 225158325,
      "is_in_post_campaign_pledging_phase": false,
      "is_launched": true,
      "launched_at": 1795031929,
      "launched_at_iso": "2026-11-18T19:58:49Z",
      "location": {
        "country": "US",
        "discover_url": "https://www.kickstarter.com/discover/places/san-francisco-ca",
        "displayable_name": "San Francisco, CA",
        "expanded_country": "United States",
        "id": 2487956,
        "is_root": false,
        "localized_name": "San Francisco",
        "name": "San Francisco",
        "short_name": "San Francisco, CA",
        "slug": "san-francisco-ca",
        "state": "CA",
        "type": "Town"
      },
      "name": "Minaal Carry-on & Daily 4.0: do more with less.",
      "percent_funded": 100.13257142857144,
      "photo_url": "https://i.kickstarter.com/assets/055/941/697/da603916b988b9b2e67f4b3bb47062f4_original.jpg?anim=false&fit=cover&gravity=auto&height=315&origin=ugc&q=92&v=179...",
      "pledged": 175232,
      "prelaunch_activated": true,
      "rewards_url": "https://www.kickstarter.com/projects/minaal/carry-on-daily-4-0-bags/rewards",
      "slug": "carry-on-daily-4-0-bags",
      "spotlight": false,
      "staff_pick": true,
      "state": "live",
      "state_changed_at": 1795031932,
      "static_usd_rate": 1,
      "url": "https://www.kickstarter.com/projects/minaal/carry-on-daily-4-0-bags",
      "usd_pledged": 175232,
      "video_url": "https://v2.kickstarter.com/1797194743-abnXPs7NUhm7yQObPewIo1FH0U2Qmvo8s3LyW2FSWN4%3D/projects/5302605/video-1478046-h264_high.mp4"
    }
  ],
  "query": {
    "category_id": null,
    "goal": null,
    "page": 1,
    "raised": null,
    "recommended": null,
    "sort": "magic",
    "staff_picks": null,
    "state": null,
    "tag": null,
    "term": null,
    "woe_id": null
  },
  "ref_tag": "discovery",
  "request_url": "https://www.kickstarter.com/discover/advanced?sort=magic&page=1&format=json",
  "search_url": "/discover?page=1&sort=magic",
  "seed": 2995328,
  "term_categories": [],
  "total_hits": 697848
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/search-projects.json`](../../../catalog/models/kickstarter/search-projects.json) · Store page: https://www.sandbase.ai/model/kickstarter/search-projects
