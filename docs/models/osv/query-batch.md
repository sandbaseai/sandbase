# OSV.dev Batch Package Vulnerabilities API: pricing, parameters and code examples

`osv/query-batch` · data API · OSV.dev · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/osv-dev.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=osv%2Fquery-batch#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Auditing a dependency list or lockfile: which of these packages at these versions have known vulnerabilities.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=osv%2Fquery-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=osv%2Fquery-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osv/query-batch", "queries": [{"name": "next", "version": "15.0.0-canary.1", "ecosystem": "npm"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('osv/query-batch', {'queries': [{'name': 'next', 'version': '15.0.0-canary.1', 'ecosystem': 'npm'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("osv/query-batch", {
  "queries": [
    {
      "name": "next",
      "version": "15.0.0-canary.1",
      "ecosystem": "npm"
    }
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "osv/query-batch", sandbase.Params{
		"queries": []any{map[string]any{
			"name": "next",
			"version": "15.0.0-canary.1",
			"ecosystem": "npm",
		}},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/osv/query-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `queries` | array | yes | 1-100 queries.  |

## Details

Check up to 100 package versions, purls or commits in one OSV.dev POST /v1/querybatch call: for each query, whether it is vulnerable and the ids of the matching vulnerabilities (with last-modified time, osv.dev link and source database/licence). Results come back in query order. Fetch details for an id with vuln, or re-run one query with query.

### When to use

Auditing a dependency list or lockfile: which of these packages at these versions have known vulnerabilities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/osv/query-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `queries` | array<string> | Yes | 1-100 queries. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Vulnerability data from OSV.dev (https://osv.dev), which aggregates the source databases named in each record's `source`. Each record remains under its sourc...",
  "count": 4,
  "observed_at_ms": 1791423053967,
  "results": [
    {
      "count": 6,
      "index": 0,
      "next_cursor": null,
      "query": {
        "commit": null,
        "ecosystem": "npm",
        "name": "lodash",
        "purl": null,
        "version": "4.17.15"
      },
      "vulnerable": true,
      "vulns": [
        {
          "id": "GHSA-29mw-wpgm-hmr9",
          "modified": "2025-09-29T21:12:31.102523Z",
          "source": {
            "database": "GitHub Advisory Database",
            "home_url": "https://github.com/github/advisory-database",
            "license": "CC-BY-4.0",
            "prefix": "GHSA"
          },
          "url": "https://osv.dev/vulnerability/GHSA-29mw-wpgm-hmr9"
        }
      ]
    }
  ],
  "source_url": "https://api.osv.dev/v1/querybatch",
  "total_vulns": 31
}
```

### Notes

- Data comes from OSV.dev open source vulnerabilities and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/osv/query-batch.json`](../../../catalog/models/osv/query-batch.json) · Store page: https://www.sandbase.ai/model/osv/query-batch
