# Particle Podcasts Transcript Mentions API: pricing, parameters and code examples

`particle/podcasts-transcript-mentions` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to see exactly where and how a company, person or product was discussed within one episode, with the dialogue around each mention.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-transcript-mentions", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-transcript-mentions', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-transcript-mentions", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-transcript-mentions", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-transcript-mentions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `entity_id` | string |  | Entity id or slug. Omit to return mentions of every entity in the episode.  |
| `context_lines` | number |  | Dialogue lines of context on each side of every mention line; adjacent windows merge.  |

## Details

The Particle Podcasts Transcript Mentions API returns dialogue excerpts and surrounding context lines for entities mentioned within a specific podcast episode. It requires an episode ID or slug, with optional parameters to narrow results to a specific entity ID, define context window sizes, or paginate. To find mentions of an entity across multiple episodes instead of a single show, use the [particle/podcasts-mentions](/apis/particle/podcasts-mentions) endpoint.

### Use cases

- Extract every conversational exchange where a competitor was discussed in a targeted episode.
- Retrieve transcript quotes and surrounding speaker dialogue when a specific executive is mentioned.
- Analyze the conversational context and sentiment around a newly launched product within an interview.
- Index episode timestamps and dialogue snippets where tracked industry terms or companies appear.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-transcript-mentions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `entity_id` | string | No | Entity id or slug. Omit to return mentions of every entity in the episode. |
| `context_lines` | number | No | Dialogue lines of context on each side of every mention line; adjacent windows merge. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a8e5ff7fde19f25ecfed12c179d6c201cb207c7e8f4fced4ca88dca03a9290d3",
      "capability": "podcasts/transcript/mentions",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "abJFpUFi0o3",
      "feedbackToken": "v1.WyJhOGU1ZmY3ZmRlMTlmMjVlY2ZlZDEyYzE3OWQ2YzIwMWNiMjA3YzdlOGY0ZmNlZDRjYTg4ZGNhMDNhOTI5MGQzIiwicGFydGljbGUiLCJwb2RjYXN0cy90cmFuc2NyaXB0L21lbnRpb25zIiwxNzk3MT...",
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
      "providerRequestId": "ea18e334-43b8-4fac-8d28-a5721f88edcc"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution results, metadata, or error details for the requested lookup. |
| `alexandria[].capability` | The specific capability invoked, here set to 'podcasts/transcript/mentions'. |
| `alexandria[].provider` | The upstream data provider service name handling the request, such as 'particle'. |
| `alexandria[].providerRequestId` | The tracking UUID assigned to the request by the underlying data provider. |
| `alexandria[].error.code` | A machine-readable string describing the error state, such as 'not_found'. |
| `alexandria[].error.status` | The HTTP status code associated with the error response, such as 404. |
| `alexandria[].error.message` | A descriptive error message explaining why the request failed and how to locate a valid ID. |

### Notes

- The episode `id` must be an episode slug or ID retrieved from an endpoint like [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search); show slugs will return a 404 error.
- When `entity_id` is specified, the response paginates across mention windows for that entity; when omitted, it pages through all mentioned entities in the episode.
- The `context_lines` parameter determines how many dialogue lines are included before and after each mention, with overlapping windows automatically merged.
- Pagination uses an opaque `cursor` string alongside a configurable `limit` parameter, and identical filters must be sent with subsequent cursor requests.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-transcript-mentions.json`](../../../catalog/models/particle/podcasts-transcript-mentions.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-transcript-mentions
