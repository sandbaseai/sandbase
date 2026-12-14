# Claude Code Docs Config Reference API: pricing, parameters and code examples

`claude-code-docs/config-reference` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To enumerate settings keys, hook events, environment variables or SKILL.md / subagent frontmatter fields, then read details with get_page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API returns structured configuration records parsed from official Claude Code reference tables, covering settings keys, hook events, environment variables, skill frontmatter, and subagent frontmatter fields. Requests accept a target reference table kind alongside optional search queries and pagination parameters.

### Use cases

- Enumerate all valid settings keys to validate local Claude Code configuration files.
- Look up supported environment variables and their purposes when setting up CI/CD environments.
- Filter hook events to identify lifecycle triggers for custom developer tooling integrations.
- Inspect frontmatter field requirements before authoring custom skills or subagents.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of configuration records matching the query parameters. |
| `entries[].name` | The identifier of the configuration entry, such as a setting key name or environment variable. |
| `entries[].description` | A text summary of what the configuration entry controls, often including Markdown links to deeper documentation. |
| `entries[].topic` | The category or functional group the configuration entry belongs to. |
| `entries[].scope` | The configuration context or file type where this entry can be applied. |
| `entries[].url` | The absolute URL pointing directly to the specific anchor section in the Claude Code documentation. |
| `kind` | The reference table type requested, such as settings. |
| `next_offset` | The integer offset to pass in the next request for pagination, or null if there are no more records. |
| `observed_at_ms` | The timestamp indicating when the reference data was parsed, in epoch milliseconds. |
| `page.markdown_url` | The source documentation URL in raw Markdown format. |

### Notes

- Pagination uses offset and limit parameters, with limit defaulting to 500 and offset defaulting to 0.
- The q parameter performs a case-insensitive substring search across the name and description fields.
- To read full documentation pages referenced in the entries, use [claude-code-docs/get-page](/apis/claude-code-docs/get-page).
- Data comes from Claude Code Docs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/config-reference.json`](../../../catalog/models/claude-code-docs/config-reference.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/config-reference
