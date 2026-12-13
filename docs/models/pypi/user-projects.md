# PyPI User Projects API: pricing, parameters and code examples

`pypi/user-projects` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/user-projects", "username": "nateprewitt"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/user-projects', {'username': 'nateprewitt'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/user-projects", {
  "username": "nateprewitt"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/user-projects", sandbase.Params{
	"username": "nateprewitt",
})
```

Same call via the path form: `POST /v1/api/pypi/user-projects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Pattern: ^[A-Za-z0-9._-]+$.  |

## Details

Projects a PyPI user owns or maintains, over XML-RPC `user_packages`: name and role (Owner or Maintainer). The HTML profile page is behind Fastly's Client Challenge, and PyPI returns an empty list for an unknown username, so an empty result carries a warning rather than `not_found`.

### When to use

Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/user-projects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "nateprewitt"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Pattern: ^[A-Za-z0-9._-]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 6,
  "observed_at_ms": 1797168188561,
  "profile_url": "https://pypi.org/user/nateprewitt/",
  "projects": [
    {
      "name": "pipenv",
      "normalized_name": "pipenv",
      "project_url": "https://pypi.org/project/pipenv/",
      "role": "Owner"
    }
  ],
  "source_url": "https://pypi.org/pypi",
  "username": "nateprewitt"
}
```

### Notes

- Data comes from PyPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/user-projects.json`](../../../catalog/models/pypi/user-projects.json) · Store page: https://www.sandbase.ai/model/pypi/user-projects
