# Kickstarter Get Project API: pricing, parameters and code examples

`kickstarter/get-project` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full detail, reward tiers and add-ons for a project found with search_projects or suggest_projects, or from a pasted kickstarter.com/projects URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/get-project"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kickstarter/get-project', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kickstarter/get-project", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kickstarter/get-project", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/kickstarter/get-project` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted project URL: https://www.kickstarter.com/projects/{creator}/{slug}[/...]. The second segment may also be the numeric project id (/projects/{creator_id}/{project_id}, which Kickstarter redirects to the slug…  |
| `slug` | string |  | Project slug, the second path segment after /projects/; the numeric project id is accepted too. Pattern: ^[a-z0-9][a-z0-9-]{0,200}$.  |
| `creator` | string |  | Creator slug or numeric creator id, the first path segment after /projects/. Pattern: ^[A-Za-z0-9_.-]{1,100}$.  |

## Details

One Kickstarter project from its public page (GET /projects/{creator}/{slug}): the `window.current_project` JSON Kickstarter embeds, with funding progress (goal, pledged, usd_pledged, percent_funded, backers_count, deadline), creator, category, location, counts of comments and updates, tags, and every reward tier and add-on (minimum pledge, backers, availability, limits, shipping, estimated delivery, included items). Works for live and finished projects; an unknown creator/slug is `not_found`.

### When to use

Full detail, reward tiers and add-ons for a project found with search_projects or suggest_projects, or from a pasted kickstarter.com/projects URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/get-project" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `creator` | string | No | Creator slug or numeric creator id, the first path segment after /projects/. Pattern: ^[A-Za-z0-9_.-]{1,100}$. |
| `slug` | string | No | Project slug, the second path segment after /projects/; the numeric project id is accepted too. Pattern: ^[a-z0-9][a-z0-9-]{0,200}$. |
| `url` | string | No | Pasted project URL: https://www.kickstarter.com/projects/{creator}/{slug}[/...]. The second segment may also be the numeric project id (/projects/{creator_id}/{project_id}, which Kickstarter redirects to the slug page). Alternative to `creator` + `slug`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "add_ons": [],
  "backers_count": 2306,
  "blurb": "Complete the Master Plan or bring about a revolution in the One-vs-Many strategy game set in the Victorian steampunk universe.",
  "category": {
    "id": 34,
    "name": "Tabletop Games",
    "parent_id": 12,
    "parent_name": "Games",
    "slug": "games/tabletop games"
  },
  "comments_count": 1457,
  "converted_pledged_amount": 164859,
  "country": "US",
  "country_displayable_name": "the United States",
  "created_at": 1633014094,
  "creator": {
    "id": 79975022,
    "name": "CrowD Games",
    "slug": "crowdgames",
    "url": "https://www.kickstarter.com/profile/crowdgames"
  },
  "currency": "USD",
  "currency_symbol": "$",
  "current_currency": "USD",
  "deadline": 1637353200,
  "deadline_iso": "2021-11-19T20:20:00Z",
  "fx_rate": 1,
  "goal": 23500,
  "id": 543943974,
  "is_in_post_campaign_pledging_phase": false,
  "is_launched": null,
  "launched_at": 1634655602,
  "launched_at_iso": "2021-10-19T15:00:02Z",
  "location": {
    "country": "US",
    "discover_url": "https://www.kickstarter.com/discover/places/tallahassee-fl",
    "displayable_name": "Tallahassee, FL",
    "expanded_country": "United States",
    "id": 2503713,
    "is_root": false,
    "localized_name": "Tallahassee",
    "name": "Tallahassee",
    "short_name": "Tallahassee, FL",
    "slug": "tallahassee-fl",
    "state": "FL",
    "type": "Town"
  },
  "name": "City of the Great Machine",
  "observed_at_ms": 1791175261663,
  "percent_funded": 701.53,
  "photo_url": "https://i.kickstarter.com/assets/035/283/086/76b5b6de1955b24a4643323eade0fc50_original.jpg?anim=false&fit=cover&gravity=auto&height=315&origin=ugc&q=92&v=163...",
  "pledged": 164859,
  "prelaunch_activated": true,
  "rewards": [
    {
      "available": null,
      "backers_count": null,
      "converted_minimum": 1,
      "currency": "USD",
      "description": "No Reward",
      "ends_at": null,
      "estimated_delivery_date": null,
      "estimated_delivery_on": null,
      "has_addons": null,
      "id": 0,
      "items": [],
      "limit": null,
      "minimum": 1,
      "remaining": null,
      "reward_type": null,
      "shipping_enabled": null,
      "shipping_preference": null,
      "shipping_type": null,
      "starts_at": null,
      "title": null,
      "title_for_backing_tier": null
    }
  ],
  "rewards_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl/rewards",
  "slug": "city-of-the-great-machine-rl",
  "source_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl",
  "spotlight": true,
  "staff_pick": false,
  "state": "successful",
  "state_changed_at": 1637353200,
  "static_usd_rate": 1,
  "stats_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl/stats.json?v=1",
  "supports_addons": false,
  "tags": [],
  "updated_at": 1790087638,
  "updates_count": 46,
  "updates_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl/posts",
  "url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl",
  "usd_pledged": 164859,
  "video_url": "https://v2.kickstarter.com/1791131073-AH9oaSONOC4M7mhMKWOByejSXXdwKxN3MhBuIaENGRg%3D/projects/4248033/video-1128999-h264_high.mp4"
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/get-project.json`](../../../catalog/models/kickstarter/get-project.json) · Store page: https://www.sandbase.ai/model/kickstarter/get-project
