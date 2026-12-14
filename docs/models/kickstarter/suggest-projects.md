# Kickstarter Suggest Projects API: pricing, parameters and code examples

`kickstarter/suggest-projects` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a project name to its id, creator and slug quickly; prefer search_projects for filtered, paginated discovery.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/suggest-projects", "term": "austin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kickstarter/suggest-projects', {'term': 'austin'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kickstarter/suggest-projects", {
  "term": "austin"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kickstarter/suggest-projects", sandbase.Params{
	"term": "austin",
})
```

Same call via the path form: `POST /v1/api/kickstarter/suggest-projects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `term` | string | yes | Text typed into the Kickstarter search box.  |

## Details

Kickstarter search-box suggestions (GET /projects/search.json?term=): the project cards Kickstarter proposes for a typed term, in every state (live, successful, canceled, ...), in one response without pagination. Same card shape as search_projects. The suggestion endpoint takes only a term and has no page or cursor: has_more and total_hits only say the term matches more projects than the suggestion box shows. To see them, call search_projects with the same term and page through it (page, next_cursor).

### When to use

Resolve a project name to its id, creator and slug quickly; prefer search_projects for filtered, paginated discovery.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/suggest-projects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"term": "austin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `term` | string | Yes | Text typed into the Kickstarter search box. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "has_more": false,
  "observed_at_ms": 1791175266283,
  "projects": [
    {
      "backers_count": 2306,
      "blurb": "Complete the Master Plan or bring about a revolution in the One-vs-Many strategy game set in the Victorian steampunk universe.",
      "category": {
        "id": 34,
        "name": "Tabletop Games",
        "parent_id": 12,
        "parent_name": "Games",
        "slug": "games/tabletop games"
      },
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
      "is_launched": true,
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
      "percent_funded": 701.5276595744681,
      "photo_url": "https://i.kickstarter.com/assets/035/283/086/76b5b6de1955b24a4643323eade0fc50_original.jpg?anim=false&fit=cover&gravity=auto&height=315&origin=ugc&q=92&v=163...",
      "pledged": 164859,
      "prelaunch_activated": true,
      "rewards_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl/rewards",
      "slug": "city-of-the-great-machine-rl",
      "spotlight": true,
      "staff_pick": false,
      "state": "successful",
      "state_changed_at": 1637353200,
      "static_usd_rate": 1,
      "url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl",
      "usd_pledged": 164859,
      "video_url": "https://v2.kickstarter.com/1791131073-AH9oaSONOC4M7mhMKWOByejSXXdwKxN3MhBuIaENGRg%3D/projects/4248033/video-1128999-h264_high.mp4"
    }
  ],
  "ref_tag": "discovery",
  "search_url": "/discover?term=city+of+the+great+machine",
  "term": "city of the great machine",
  "term_categories": [],
  "total_hits": 5
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/suggest-projects.json`](../../../catalog/models/kickstarter/suggest-projects.json) · Store page: https://www.sandbase.ai/model/kickstarter/suggest-projects
