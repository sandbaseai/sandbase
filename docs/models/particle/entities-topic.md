# Particle Entities Topic API: pricing, parameters and code examples

`particle/entities-topic` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to place a topic in the taxonomy and see its neighbours.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-topic", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-topic', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-topic", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-topic", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/entities-topic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Topic id, ancestry slug (technology/artificial-intelligence) or path hash.  |

## Details

This API retrieves a single taxonomy topic alongside its breadcrumb ancestors and prominent direct child topics. It requires a topic identifier supplied as a topic ID, an ancestry slug path, or a path hash. The response returns classification hierarchy data rather than podcast media or transcript passages.

### Use cases

- Render breadcrumb navigation menus for podcast category and topic browsing.
- Inspect the immediate subtopics under a specific category branch.
- Resolve hierarchical parent-child relationships from a taxonomy slug.
- Verify topic placement within the taxonomy tree before fetching show or episode lists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-topic" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Topic id, ancestry slug (technology/artificial-intelligence) or path hash. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "06c49073832955839371d43d3e8137489774dc103af0b0f031ddbd78e8eee0f7",
      "capability": "entities/topic",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aVNcfFua_dc",
      "feedbackToken": "v1.WyIwNmM0OTA3MzgzMjk1NTgzOTM3MWQ0M2QzZTgxMzc0ODk3NzRkYzEwM2FmMGIwZjAzMWRkYmQ3OGU4ZWVlMGY3IiwicGFydGljbGUiLCJlbnRpdGllcy90b3BpYyIsMTc5NzE4MTAwMF0.BmcJF6NO9q...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "particle",
      "providerRequestId": "d671bc53-746e-4666-b880-0527531c9148"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request record. |
| `alexandria[].capability` | The capability or endpoint path evaluated for the request, such as entities/topic. |
| `alexandria[].error.code` | Machine-readable error string returned when the topic cannot be located. |
| `alexandria[].error.message` | Human-readable description explaining why the topic lookup failed. |
| `alexandria[].error.status` | HTTP status code associated with the outcome, such as 404 for missing records. |
| `alexandria[].provider` | Identifier of the data provider that processed the query. |
| `alexandria[].providerRequestId` | UUID assigned by the provider to track the specific request execution. |

### Notes

- The id parameter accepts an internal topic ID, an ancestry slug such as technology/artificial-intelligence, or a path hash.
- Direct child topics returned by this endpoint are capped by prominence; to page through all children for a parent node, use [particle/entities-topics](/apis/particle/entities-topics).
- To retrieve shows classified under a topic, use [particle/podcasts-list](/apis/particle/podcasts-list); for matching episodes, use [particle/podcasts-episodes-list](/apis/particle/podcasts-episodes-list).
- Requests for missing or invalid IDs return a 404 error object with suggestions for reporting missing data.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-topic.json`](../../../catalog/models/particle/entities-topic.json) · Store page: https://www.sandbase.ai/model/particle/entities-topic
