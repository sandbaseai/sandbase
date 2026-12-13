# Claude Code Docs Config Reference API: pricing, parameters and code examples

`claude-code-docs/config-reference` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To enumerate settings keys, hook events, environment variables or SKILL.md / subagent frontmatter fields, then read details with get_page.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/config-reference", "kind": "settings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-code-docs/config-reference', {'kind': 'settings'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-code-docs/config-reference", {
  "kind": "settings"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-code-docs/config-reference", sandbase.Params{
	"kind": "settings",
})
```

Same call via the path form: `POST /v1/api/claude-code-docs/config-reference` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive substring matched against name and description.  |
| `kind` | string | yes | Which reference table to return.  |
| `limit` | number |  | Defaults to 500.  |
| `offset` | number |  | Defaults to 0.  |

## Details

Claude Code configuration surfaces as records, parsed from the official reference tables: every settings key (settings-reference: key, description, topic, scope), hook event (hooks: event, when it fires), environment variable (env-vars: variable, purpose), skill frontmatter field (skills) and subagent frontmatter field (sub-agents). Each record links to its section when the page has one.

### When to use

To enumerate settings keys, hook events, environment variables or SKILL.md / subagent frontmatter fields, then read details with get_page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/config-reference" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kind": "settings"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kind` | string | Yes | Which reference table to return. |
| `limit` | number | No | Defaults to 500. |
| `offset` | number | No | Defaults to 0. |
| `q` | string | No | Case-insensitive substring matched against name and description. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 260,
  "entries": [
    {
      "anchor": "advisormodel",
      "description": "Pick which model answers when Claude asks the [advisor tool](https://code.claude.com/docs/en/advisor.md)",
      "name": "advisorModel",
      "required": null,
      "scope": "Any file",
      "topic": "Model and responses",
      "url": "https://code.claude.com/docs/en/settings-reference#advisormodel"
    }
  ],
  "kind": "settings",
  "listed_count": 260,
  "next_offset": null,
  "observed_at_ms": 1797167772486,
  "page": {
    "markdown_url": "https://code.claude.com/docs/en/settings-reference.md",
    "path": "settings-reference",
    "title": "All settings",
    "url": "https://code.claude.com/docs/en/settings-reference"
  },
  "query": {
    "limit": 500,
    "offset": 0,
    "q": null
  },
  "source_url": "https://code.claude.com/docs/en/settings-reference.md",
  "total_count": 260
}
```

### Notes

- Data comes from Claude Code Docs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/config-reference.json`](../../../catalog/models/claude-code-docs/config-reference.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/config-reference
