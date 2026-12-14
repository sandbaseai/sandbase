# PyPI User Projects API: pricing, parameters and code examples

`pypi/user-projects` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find every package published or maintained by a given PyPI username (from a project's ownership or maintainer links).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API returns the list of packages owned or maintained by a specific PyPI account, including the user's role on each package. It requires a PyPI username as input.

### Use cases

- Audit supply chain risk by mapping all packages maintained by a single developer account.
- Discover other libraries published by the author or maintainer of a specific Python package.
- Verify project ownership status during developer credential reviews or open-source audits.
- Track maintainer portfolios across the Python packaging ecosystem.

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

### Response fields

| Field | Meaning |
|---|---|
| `username` | The PyPI username specified in the request. |
| `count` | The total number of packages associated with the user account. |
| `observed_at_ms` | Timestamp representing when the profile data was retrieved, expressed in milliseconds since the Unix epoch. |
| `profile_url` | Web URL pointing to the user's public profile page on PyPI. |
| `projects[]` | List of projects that the user owns or maintains. |
| `projects[].name` | The display name of the Python package. |
| `projects[].normalized_name` | The normalized canonical package name conforming to PEP 503. |
| `projects[].project_url` | The direct web URL to the package on PyPI. |
| `projects[].role` | The user's permission level on the package, typically 'Owner' or 'Maintainer'. |
| `source_url` | The upstream PyPI service endpoint queried for this user's project list. |

### Notes

- The `username` parameter accepts characters matching the regex pattern `^[A-Za-z0-9._-]+$`.
- PyPI returns an empty list for unknown usernames instead of a 404 status code, meaning non-existent users will return a count of zero.
- To retrieve release information and package details for any discovered package, see [pypi/project](/apis/pypi/project).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/user-projects.json`](../../../catalog/models/pypi/user-projects.json) · Store page: https://www.sandbase.ai/model/pypi/user-projects
