# Particle Entities Mentions API: pricing, parameters and code examples

`particle/entities-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use to resolve an entity slug to its record and its linked company or person.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-mentions", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-mentions', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-mentions", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-mentions", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/entities-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Entity slug (sam-altman, apple) or id. A person slug also resolves, to that person's linked entity.  |

## Details

The Particle Entities Mentions API returns a single knowledge-graph entity record matching a specified identifier. It requires an entity ID or slug and provides core details such as the entity's name, slug, type, description, and linked company or person profiles. If you need specific dialogue lines or episode occurrences where an entity is discussed, use specialized mention and episode endpoints instead.

### Use cases

- Resolve a person or company slug to its primary knowledge-graph entity profile.
- Retrieve the canonical record and metadata description associated with a specific entity ID.
- Map an entity identifier to its corresponding linked person profile.
- Verify the existence and type classification of an entity before querying historical podcast occurrences.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Entity slug (sam-altman, apple) or id. A person slug also resolves, to that person's linked entity. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ee2912eea21069ec739630020aa0eaeac8afaec13ddbc7cb9fcf4cc57b0f533b",
      "capability": "entities/mentions",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aeCHNNkhNI-",
      "feedbackToken": "v1.WyJlZTI5MTJlZWEyMTA2OWVjNzM5NjMwMDIwYWEwZWFlYWM4YWZhZWMxM2RkYmM3Y2I5ZmNmNGNjNTdiMGY1MzNiIiwicGFydGljbGUiLCJlbnRpdGllcy9tZW50aW9ucyIsMTc5NzE4MDk5N10.aQw02P...",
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
      "providerRequestId": "cac12c31-1e1d-4b49-87bf-4e99caf083eb"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of result objects returned by the query processing layer. |
| `alexandria[].alexandriaId` | The unique hex-encoded tracking identifier for this specific API operation. |
| `alexandria[].capability` | The specific service capability that handled the request, in this case 'entities/mentions'. |
| `alexandria[].error.code` | The machine-readable error string, such as 'not_found' when the ID cannot be resolved. |
| `alexandria[].error.message` | The human-readable description explaining why the lookup failed and suggesting remediation steps. |
| `alexandria[].error.status` | The HTTP status code associated with the error response, such as 404. |
| `alexandria[].feedbackRef` | An alphanumeric reference token used when submitting feedback about the query result. |
| `alexandria[].provider` | The name of the backend data source provider, which is 'particle'. |
| `alexandria[].providerRequestId` | A UUID string assigned by the provider to track this individual request. |

### Notes

- Accepts either a standardized entity ID or a slug (such as 'sam-altman' or 'apple'), and will also resolve person slugs directly to the linked entity.
- If an invalid or unknown ID is passed, the API returns a 404 status code inside the 'error' object rather than returning an empty array.
- To find valid entity IDs or slugs prior to lookup, search entities using [particle/entities-search](/apis/particle/entities-search).
- To retrieve timestamps and dialogue occurrences of an entity across audio transcripts, query [particle/podcasts-mentions](/apis/particle/podcasts-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-mentions.json`](../../../catalog/models/particle/entities-mentions.json) · Store page: https://www.sandbase.ai/model/particle/entities-mentions
