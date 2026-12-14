# Kickstarter Suggest Projects API: pricing, parameters and code examples

`kickstarter/suggest-projects` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a project name to its id, creator and slug quickly; prefer search_projects for filtered, paginated discovery.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns Kickstarter search suggestion cards that match a typed query string across any campaign status. It requires a single search term and returns a fixed batch of suggestions in a single response.

### Use cases

- Resolve a Kickstarter project title to its unique project ID and slug.
- Implement real-time autocomplete suggestions for Kickstarter project searches in an application.
- Identify the creator name and profile URL associated with a campaign title.
- Quickly check funding status and pledge metrics for known project names without paginating.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "has_more": true,
  "observed_at_ms": 1797196960363,
  "projects": [
    {
      "backers_count": 67,
      "blurb": "A 5-song EP written by Austin Alexander Yount & friends, recorded and produced on the east side of Nashville, Tennessee.",
      "category": {
        "id": 14,
        "name": "Music",
        "parent_id": null,
        "parent_name": null,
        "slug": "music"
      },
      "converted_pledged_amount": 6160,
      "country": "US",
      "country_displayable_name": "the United States",
      "created_at": 1487719071,
      "creator": {
        "id": 1064735522,
        "name": "Austin Alexander Yount",
        "slug": null,
        "url": "https://www.kickstarter.com/profile/1064735522"
      },
      "currency": "USD",
      "currency_symbol": "$",
      "current_currency": "USD",
      "deadline": 1499622613,
      "deadline_iso": "2017-07-09T17:50:13Z",
      "fx_rate": 1,
      "goal": 6000,
      "id": 339723959,
      "is_in_post_campaign_pledging_phase": false,
      "is_launched": true,
      "launched_at": 1497030613,
      "launched_at_iso": "2017-06-09T17:50:13Z",
      "location": {
        "country": "US",
        "discover_url": "https://www.kickstarter.com/discover/places/nashville-tn",
        "displayable_name": "Nashville, TN",
        "expanded_country": "United States",
        "id": 2457170,
        "is_root": false,
        "localized_name": "Nashville",
        "name": "Nashville",
        "short_name": "Nashville, TN",
        "slug": "nashville-tn",
        "state": "TN",
        "type": "Town"
      },
      "name": "Austin Alexander Yount EP",
      "percent_funded": 102.66666666666666,
      "photo_url": "https://i.kickstarter.com/assets/015/601/539/010c21186bb2fc0eaa02a148c2839b79_original.jpg?anim=false&fit=cover&gravity=auto&height=315&origin=ugc&q=92&v=148...",
      "pledged": 6160,
      "prelaunch_activated": false,
      "rewards_url": "https://www.kickstarter.com/projects/1064735522/austin-alexander-yount-ep/rewards",
      "slug": "austin-alexander-yount-ep",
      "spotlight": true,
      "staff_pick": false,
      "state": "successful",
      "state_changed_at": 1499622613,
      "static_usd_rate": 1,
      "url": "https://www.kickstarter.com/projects/1064735522/austin-alexander-yount-ep",
      "usd_pledged": 6160,
      "video_url": "https://v2.kickstarter.com/1797196959-LlA3c6l4NrTPf21ve3u5tX85EFEQOWfHur4Ddir%2FWa8%3D/projects/2849694/video-787161-h264_high.mp4"
    }
  ],
  "ref_tag": "discovery",
  "search_url": "/discover?term=austin",
  "term": "austin",
  "term_categories": [],
  "total_hits": 7509
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of suggested project items returned in the current response. |
| `has_more` | Indicates whether additional matching projects exist on Kickstarter beyond the returned suggestions. |
| `total_hits` | The total number of projects matching the search term across the entire platform. |
| `projects[].id` | The unique numerical identifier for the Kickstarter project. |
| `projects[].name` | The full title of the project. |
| `projects[].slug` | The URL-friendly identifier string for the campaign. |
| `projects[].state` | The campaign status, such as successful, live, or canceled. |
| `projects[].pledged` | The total amount pledged in the campaign's native currency. |
| `projects[].percent_funded` | The percentage of the funding goal achieved by the campaign. |
| `projects[].creator.name` | The display name of the project creator. |

### Notes

- This endpoint does not support pagination parameters; `has_more` and `total_hits` simply indicate additional matches exist on Kickstarter.
- To access full paginated discovery or apply filters, use [kickstarter/search-projects](/apis/kickstarter/search-projects) with the same search term.
- To fetch complete details for an individual project found in the suggestions, pass the project ID or slug to [kickstarter/get-project](/apis/kickstarter/get-project).
- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/suggest-projects.json`](../../../catalog/models/kickstarter/suggest-projects.json) · Store page: https://www.sandbase.ai/model/kickstarter/suggest-projects
