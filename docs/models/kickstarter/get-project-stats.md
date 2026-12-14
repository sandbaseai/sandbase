# Kickstarter Get Project Stats API: pricing, parameters and code examples

`kickstarter/get-project-stats` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Refresh backers and pledged totals for a known project without re-reading the full page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/get-project-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kickstarter/get-project-stats', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kickstarter/get-project-stats", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kickstarter/get-project-stats", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/kickstarter/get-project-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted project URL: https://www.kickstarter.com/projects/{creator}/{slug}[/...]. Alternative to `creator` + `slug`.  |
| `slug` | string |  | Project slug, the second path segment after /projects/. Pattern: ^[a-z0-9][a-z0-9-]{0,200}$.  |
| `creator` | string |  | Creator slug or numeric creator id, the first path segment after /projects/. Pattern: ^[A-Za-z0-9_.-]{1,100}$.  |

## Details

This API returns real-time funding statistics and status indicators for a specific Kickstarter campaign, including current pledged amounts, backer counts, and comment totals. It requires either a full campaign `url` or both the `creator` and `slug` path identifiers.

### Use cases

- Polling pledged totals and backer counts at short intervals during an active campaign.
- Updating high-level dashboard metrics for tracked projects without fetching full campaign details.
- Detecting when a project changes state, such as transitioning to successful or ended.
- Monitoring community activity velocity by tracking changes in comment counts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/get-project-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"creator": "crowdgames", "slug": "city-of-the-great-machine-rl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `creator` | string | No | Creator slug or numeric creator id, the first path segment after /projects/. Pattern: ^[A-Za-z0-9_.-]{1,100}$. |
| `slug` | string | No | Project slug, the second path segment after /projects/. Pattern: ^[a-z0-9][a-z0-9-]{0,200}$. |
| `url` | string | No | Pasted project URL: https://www.kickstarter.com/projects/{creator}/{slug}[/...]. Alternative to `creator` + `slug`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "backers_count": 2306,
  "comments_count": 1457,
  "comments_for_display_count": 482,
  "observed_at_ms": 1797263154533,
  "pledged": 164859,
  "project_id": 543943974,
  "project_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl",
  "source_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl/stats.json?v=1",
  "state": "successful",
  "state_changed_at": 1637353200
}
```

### Response fields

| Field | Meaning |
|---|---|
| `backers_count` | Total number of users who have pledged money to the campaign. |
| `comments_count` | Total number of comments left on the campaign, including replies. |
| `comments_for_display_count` | Number of top-level or visible comments displayed directly on the campaign page. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the project metrics were observed. |
| `pledged` | Total amount of funds committed to the project, expressed as an integer in the project's native currency. |
| `project_id` | Unique numeric identifier for the project. |
| `project_url` | Canonical web address of the project on Kickstarter. |
| `state` | Current status of the project, such as 'successful', 'live', or 'failed'. |
| `state_changed_at` | Unix timestamp in seconds recording when the campaign last transitioned states. |

### Notes

- You can target a project by providing either a complete `url` or both the `creator` and `slug` parameters.
- Requests for unknown or deleted campaigns return a `not_found` error response.
- For complete project metadata, reward tiers, and creator details, use [kickstarter/get-project](/apis/kickstarter/get-project).
- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/get-project-stats.json`](../../../catalog/models/kickstarter/get-project-stats.json) · Store page: https://www.sandbase.ai/model/kickstarter/get-project-stats
