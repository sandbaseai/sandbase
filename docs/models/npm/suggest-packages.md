# npm Suggest Packages API: pricing, parameters and code examples

`npm/suggest-packages` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/suggest-packages", "query": "react-rout"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/suggest-packages', {'query': 'react-rout'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/suggest-packages", {
  "query": "react-rout"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/suggest-packages", sandbase.Params{
	"query": "react-rout",
})
```

Same call via the path form: `POST /v1/api/npm/suggest-packages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Prefix or words typed so far, e.g. `react-rout`.  |

## Details

Typeahead suggestions from npmjs.com (`/search/suggestions?q=`): the handful of packages the site proposes for a prefix, each with latest version, description, publisher, post date, weekly/monthly downloads and dependents count.

### When to use

Resolve a partial or misspelled package name to real package names quickly; use `search_packages` for full result pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/suggest-packages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "react-rout"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Prefix or words typed so far, e.g. `react-rout`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797196967399,
  "query": "react-rout",
  "source_url": "https://www.npmjs.com/search/suggestions?q=react-rout",
  "suggestions": [
    {
      "dependents": 0,
      "description": "Ouroboros, the agent harness: agents with durable memory that live where you talk (terminal, Teams, iMessage, mail, voice) and use real tools. Start with npx...",
      "downloads": {
        "monthly": 183346,
        "weekly": 23260
      },
      "name": "@ouro.bot/cli",
      "package_url": "https://www.npmjs.com/package/@ouro.bot/cli",
      "published_at": "2026-12-09T11:08:13.252Z",
      "publisher": "GitHub Actions",
      "version": "0.1.0-alpha.1836"
    }
  ]
}
```

### Notes

- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/suggest-packages.json`](../../../catalog/models/npm/suggest-packages.json) · Store page: https://www.sandbase.ai/model/npm/suggest-packages
