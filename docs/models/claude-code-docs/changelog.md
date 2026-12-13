# Claude Code Docs Changelog API: pricing, parameters and code examples

`claude-code-docs/changelog` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To check when a Claude Code feature, flag or fix shipped, or what changed since a given version.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/changelog"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-code-docs/changelog', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-code-docs/changelog", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-code-docs/changelog", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-code-docs/changelog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Keep only items containing this text (case-insensitive) and the releases that have one.  |
| `limit` | number |  | Releases per page. Defaults to 10.  |
| `offset` | number |  | Defaults to 0.  |
| `version` | string |  | Exact version, e.g. `2.1.300`. Pattern: ^v?[0-9]+(\.[0-9]+)*$.  |
| `since_version` | string |  | Only releases newer than this version. Pattern: ^v?[0-9]+(\.[0-9]+)*$.  |

## Details

Claude Code release notes from the official changelog page (GET /docs/en/changelog.md), newest first: version, date and each change item with its category. Filter by exact `version`, `since_version` (strictly newer) or `q` (items containing the text); paginated with `limit`/`offset`. An unknown `version` is `not_found`.

### When to use

To check when a Claude Code feature, flag or fix shipped, or what changed since a given version.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/changelog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Releases per page. Defaults to 10. |
| `offset` | number | No | Defaults to 0. |
| `q` | string | No | Keep only items containing this text (case-insensitive) and the releases that have one. |
| `since_version` | string | No | Only releases newer than this version. Pattern: ^v?[0-9]+(\.[0-9]+)*$. |
| `version` | string | No | Exact version, e.g. `2.1.300`. Pattern: ^v?[0-9]+(\.[0-9]+)*$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "entries": [
    {
      "date": "2026-10-14",
      "date_text": "October 14, 2026",
      "item_count": 88,
      "items": [
        {
          "category": "Added",
          "text": "Added `virtualText` to a mod's prompt decorations: text drawn in the prompt box that never enters the draft or the submitted prompt"
        }
      ],
      "url": "https://code.claude.com/docs/en/changelog#2-1-300",
      "version": "2.1.300"
    }
  ],
  "latest_version": "2.1.319",
  "next_offset": null,
  "observed_at_ms": 1794248534731,
  "query": {
    "limit": 10,
    "offset": 0,
    "q": null,
    "since_version": null,
    "version": "2.1.300"
  },
  "source_url": "https://code.claude.com/docs/en/changelog.md",
  "total_count": 1
}
```

### Notes

- Data comes from Claude Code Docs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/changelog.json`](../../../catalog/models/claude-code-docs/changelog.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/changelog
