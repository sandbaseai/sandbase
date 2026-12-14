# npm Search Packages API: pricing, parameters and code examples

`npm/search-packages` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find npm packages by words, keyword, author or scope before looking one up by name; the registry returns up to 250 hits per page and reports the total.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/search-packages", "query": "keywords:cli author:sindresorhus"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/search-packages', {'query': 'keywords:cli author:sindresorhus'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/search-packages", {
  "query": "keywords:cli author:sindresorhus"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/search-packages", sandbase.Params{
	"query": "keywords:cli author:sindresorhus",
})
```

Same call via the path form: `POST /v1/api/npm/search-packages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `size` | number |  | Hits per page (registry maximum 250).  |
| `query` | string | yes | Search text; qualifiers such as `keywords:cli author:sindresorhus` are passed through unchanged.  |
| `cursor` | string |  | `next_cursor` from a previous page (the registry `from` offset). Pattern: ^[0-9]+$.  |

## Details

Full-text package search on the npm registry (`registry.npmjs.org/-/v1/search`): every hit with its latest version, description, keywords, license, publisher and maintainers, post date, links, weekly and monthly downloads, dependents count and npm's quality/popularity/maintenance score. Supports the registry's query qualifiers (`keywords:cli`, `author:sindresorhus`, `scope:types`, `not:deprecated`, `is:unstable`). Pages of `size` hits; `cursor` is the offset of the next page.

### When to use

Find npm packages by words, keyword, author or scope before looking one up by name; the registry returns up to 250 hits per page and reports the total.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/search-packages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "keywords:cli author:sindresorhus"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | `next_cursor` from a previous page (the registry `from` offset). Pattern: ^[0-9]+$. |
| `query` | string | Yes | Search text; qualifiers such as `keywords:cli author:sindresorhus` are passed through unchanged. |
| `size` | number | No | Hits per page (registry maximum 250). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797196967145,
  "query": "keywords:cli author:sindresorhus",
  "results": [
    {
      "dependents": 161205,
      "description": "Terminal string styling done right",
      "downloads": {
        "monthly": 2867776326,
        "weekly": 696282040
      },
      "insecure": false,
      "keywords": [
        "color"
      ],
      "license": "MIT",
      "links": {
        "bugs": "https://github.com/chalk/chalk/issues",
        "homepage": "https://github.com/chalk/chalk#readme",
        "npm": "https://www.npmjs.com/package/chalk",
        "repository": "git+https://github.com/chalk/chalk.git"
      },
      "maintainers": [
        "sindresorhus"
      ],
      "name": "chalk",
      "published_at": "2026-09-27T03:40:44.397Z",
      "publisher": "sindresorhus",
      "score": {
        "final": 111.2078,
        "maintenance": 1,
        "popularity": 1,
        "quality": 1
      },
      "version": "6.0.1"
    }
  ],
  "source_url": "https://registry.npmjs.org/-/v1/search?text=keywords%3Acli+author%3Asindresorhus&size=20&from=0",
  "total": 200
}
```

### Notes

- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/search-packages.json`](../../../catalog/models/npm/search-packages.json) · Store page: https://www.sandbase.ai/model/npm/search-packages
