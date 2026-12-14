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

Live funding counters the project page polls (GET /projects/{creator}/{slug}/stats.json?v=1, CDN-cached for 5 s): state, backers_count, pledged (project currency), comments_count. ~170 bytes; the cheapest way to track a campaign's progress. Unknown projects are `not_found`.

### When to use

Refresh backers and pledged totals for a known project without re-reading the full page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/get-project-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `creator` | string | No | Creator slug or numeric creator id, the first path segment after /projects/. Pattern: ^[A-Za-z0-9_.-]{1,100}$. |
| `slug` | string | No | Project slug, the second path segment after /projects/. Pattern: ^[a-z0-9][a-z0-9-]{0,200}$. |
| `url` | string | No | Pasted project URL: https://www.kickstarter.com/projects/{creator}/{slug}[/...]. Alternative to `creator` + `slug`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "backers_count": 2306,
  "comments_count": 1457,
  "comments_for_display_count": 482,
  "observed_at_ms": 1791175243067,
  "pledged": 164859,
  "project_id": 543943974,
  "project_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl",
  "source_url": "https://www.kickstarter.com/projects/crowdgames/city-of-the-great-machine-rl/stats.json?v=1",
  "state": "successful",
  "state_changed_at": 1637353200
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/get-project-stats.json`](../../../catalog/models/kickstarter/get-project-stats.json) · Store page: https://www.sandbase.ai/model/kickstarter/get-project-stats
