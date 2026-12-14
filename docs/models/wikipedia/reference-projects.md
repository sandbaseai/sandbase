# Wikipedia Reference Projects API: pricing, parameters and code examples

`wikipedia/reference-projects` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

List the Wikimedia projects available for lookup, to find the project identifier for a language and project type, such as `ptwiki` for Portuguese Wikipedia or `frwiktionary`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/reference-projects"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/reference-projects', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wikipedia/reference-projects", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wikipedia/reference-projects", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/wikipedia/reference-projects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string |  | Only projects of this type, for example `wiki` for Wikipedia.  |
| `language` | string |  | Only projects in this language code, for example `de`.  |

## Details

The Wikipedia Reference Projects API returns a list of Wikimedia projects and their system identifiers, such as those for Wikipedia or Wiktionary editions. It accepts optional filter parameters for language code and project type, returning roughly 900 projects when queried without filters.

### Use cases

- Find the project identifier needed to query specific language editions of Wikimedia projects.
- List all available Wikipedia language editions by filtering on the project code.
- Retrieve base website URLs for Wikimedia projects matching a specific language code.
- Discover all Wikimedia project variants available for a less common or regional language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/reference-projects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Only projects in this language code, for example `de`. |
| `code` | string | No | Only projects of this type, for example `wiki` for Wikipedia. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "code": "wiki",
    "identifier": "gagwiki",
    "in_language": {
      "identifier": "gag"
    },
    "name": "Vikipediya",
    "url": "https://gag.wikipedia.org"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].code` | The project type classification, such as wiki for Wikipedia. |
| `[].identifier` | The unique internal identifier for the project, combining language code and project type (for example, gagwiki). |
| `[].in_language` | Object containing language metadata for the project. |
| `[].in_language.identifier` | The ISO language code associated with the project, such as gag or kbp. |
| `[].name` | The localized display name of the project in its target language. |
| `[].url` | The canonical HTTPS base URL of the project's website. |

### Notes

- Both language and code query parameters are optional; sending an empty object returns all projects.
- Use [wikipedia/reference-languages](/apis/wikipedia/reference-languages) to look up valid language codes to supply to the language parameter.
- The response returns an array directly at the root rather than nested inside an envelope object.
- Data comes from Wikipedia and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/reference-projects.json`](../../../catalog/models/wikipedia/reference-projects.json) · Store page: https://www.sandbase.ai/model/wikipedia/reference-projects
