# Claude Help Center List Collections API: pricing, parameters and code examples

`claude-help/list-collections` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To see how the Claude Help Center is organized (Claude, Pro and Max plans, Team and Enterprise, Claude Code, API and Console, privacy and legal, and so on) and to get a `collection_id` for list_articles or…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/list-collections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/list-collections', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/list-collections", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/list-collections", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-help/list-collections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `locale` | string |  | Help center locale as it appears in URLs. Defaults to `en`.  |

## Details

The Claude Help Center's top-level collections (GET /{locale}/home.json, the home page's JSON twin) with id, name, description, article count and URL.

### When to use

To see how the Claude Help Center is organized (Claude, Pro and Max plans, Team and Enterprise, Claude Code, API and Console, privacy and legal, and so on) and to get a `collection_id` for list_articles or search_articles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/list-collections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `locale` | string | No | Help center locale as it appears in URLs. Defaults to `en`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collections": [
    {
      "article_count": 85,
      "collection_id": "4078531",
      "description": "Get started with Claude across everyday conversations, projects, and files.",
      "name": "Claude",
      "slug": "claude",
      "url": "https://support.claude.com/en/collections/4078531-claude"
    }
  ],
  "count": 15,
  "locale": "en",
  "observed_at_ms": 1792694082328,
  "source_url": "https://support.claude.com/en/home.json"
}
```

### Notes

- Data comes from Claude Help Center through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/list-collections.json`](../../../catalog/models/claude-help/list-collections.json) · Store page: https://www.sandbase.ai/model/claude-help/list-collections
