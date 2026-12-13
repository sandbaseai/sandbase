# Particle Podcasts Episode Entities API: pricing, parameters and code examples

`particle/podcasts-episode-entities` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for what an episode was about in named things: the companies, people and products it discussed, ranked by salience.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-entities", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-entities', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-entities", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-entities", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-entities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns knowledge-graph entities mentioned during a podcast episode, including companies, people, and products, ranked by salience and occurrence counts. It requires an episode identifier or slug as an input parameter. Optional pagination parameters allow you to limit record counts or paginate using a cursor.

### Use cases

- Extract the key companies, people, and products discussed throughout a podcast episode.
- Rank mentioned entities by topical salience to determine the episode's primary subjects.
- Tag and categorize episode archive records with structured knowledge-graph entities.
- Identify which commercial brands or public figures were referenced in an episode.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-entities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "27df381f77a40a37cc6126237d81745bd042933b5e4d3518efa6a74c7e3a012b",
      "capability": "podcasts/episode/entities",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aUoib_7O9ky",
      "feedbackToken": "v1.WyIyN2RmMzgxZjc3YTQwYTM3Y2M2MTI2MjM3ZDgxNzQ1YmQwNDI5MzNiNWU0ZDM1MThlZmE2YTc0YzdlM2EwMTJiIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlL2VudGl0aWVzIiwxNzk3MTgwOT...",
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
      "providerRequestId": "a497cad2-22b2-4569-9bf7-5d0bbdc90dab"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the API capability execution results and metadata. |
| `alexandria[].alexandriaId` | Unique internal identifier for the platform operation execution. |
| `alexandria[].capability` | The capability called by the request, specifically podcasts/episode/entities. |
| `alexandria[].error.code` | Error code string returned when the request fails, such as not_found. |
| `alexandria[].error.message` | Explanation of the error, specifying why the identifier could not be matched. |
| `alexandria[].error.status` | HTTP-style numerical status code for the error, such as 404. |
| `alexandria[].feedbackToken` | Opaque token string used to submit feedback about the execution result. |
| `alexandria[].provider` | The upstream data provider identifier, returned as particle. |
| `alexandria[].providerRequestId` | Unique request identifier generated by the provider service. |

### Notes

- Episode identifiers must be specific episode IDs or slugs, obtained from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or episode listings; podcast show slugs are not accepted.
- Omit the limit parameter to receive all entities, or pass a number to restrict the batch size.
- Pagination uses an opaque cursor string returned from previous pages, which must be submitted alongside the original filter arguments.
- To find exact dialogue timestamp occurrences for each entity rather than aggregate salience, use [particle/podcasts-transcript-mentions](/apis/particle/podcasts-transcript-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-entities.json`](../../../catalog/models/particle/podcasts-episode-entities.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-entities
