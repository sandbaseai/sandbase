# npm Get Version Downloads API: pricing, parameters and code examples

`npm/get-version-downloads` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

See which versions of a package are actually installed this week (major-version adoption, whether a deprecated line is still in use).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/get-version-downloads", "package": "express"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/get-version-downloads', {'package': 'express'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/get-version-downloads", {
  "package": "express"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/get-version-downloads", sandbase.Params{
	"package": "express",
})
```

Same call via the path form: `POST /v1/api/npm/get-version-downloads` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `package` | string | yes | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$.  |

## Details

Returns download counts from the previous seven days broken down by individual published versions of an npm package, sorted from highest to lowest volume. It requires a single package name, supporting standard names as well as unencoded scoped packages. The response includes version-level counts alongside the overall aggregate total for the week.

### Use cases

- Track adoption rates of a newly released major or minor version relative to older releases.
- Assess whether deprecated package versions still receive enough traffic to require critical security backports.
- Determine the most active legacy release lines across an ecosystem to prioritize maintenance efforts.
- Verify whether users have migrated off an unmaintained release following a deprecation notice.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/get-version-downloads" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"package": "express"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `package` | string | Yes | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797196966071,
  "package": "express",
  "period": "last-week",
  "source_url": "https://api.npmjs.org/versions/express/last-week",
  "total": 226355180,
  "versions": [
    {
      "downloads": 68493102,
      "version": "5.2.1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the download data was recorded. |
| `package` | The npm package name queried, including scope prefixes where applicable. |
| `period` | The reporting interval for the download counts, fixed to `last-week`. |
| `source_url` | The canonical npm API URL from which the version download data was gathered. |
| `total` | Total count of downloads across all published versions combined over the last week. |
| `versions[]` | List of version download records, sorted in descending order by download count. |
| `versions[].downloads` | Number of downloads recorded for this specific version during the last week. |
| `versions[].version` | Semantic version identifier for the published release. |

### Notes

- Package names must be provided without URL encoding, including scoped packages (for example, `@types/node`).
- Version-level granularity is only provided by npm for the `last-week` time window; historical version breakdowns are not available.
- If the package does not exist in the npm registry, the request results in a `not_found` error.
- To retrieve historical download ranges or daily totals for the overall package, see [npm/get-download-range](/apis/npm/get-download-range) or [npm/get-downloads](/apis/npm/get-downloads).
- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/get-version-downloads.json`](../../../catalog/models/npm/get-version-downloads.json) · Store page: https://www.sandbase.ai/model/npm/get-version-downloads
