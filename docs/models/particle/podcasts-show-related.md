# Particle Podcasts Show Related API: pricing, parameters and code examples

`particle/podcasts-show-related` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for shows like this one: competitive sets, a listener's next show, or the peer set a sponsor or guest pitch cites.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-related", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-related', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-related", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-related", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass basis to attach, per result, the signals behind the pairing: content similarity, shared topics, shared guests by name, same publisher, shared sponsors.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `min_score` | number |  | Only results at or above this fused score; the band field is the recommended way to filter.  |
| `min_popularity` | number |  | Only shows at or above this popularity percentile.  |
| `suitability_tier` | string |  | Only shows whose latest brand-suitability assessment is this IAB Tech Lab tier. Shows never assessed are excluded when set.  |
| `publishing_status` | string |  | Only active (episode in the last 90 days) or dormant shows.  |
| `exclude_same_publisher` | boolean |  | Drop shows from the source show's own publisher.  |

## Details

Returns a ranked list of podcasts related to a specified show, ordered from strongest match to weakest match along with calibrated similarity bands. It accepts an identifier such as a Particle ID, podcast slug, or Apple collection ID, alongside optional filters for language, status, and publisher exclusion. You can also pass include=basis to receive the specific signals driving each relationship.

### Use cases

- Compile competitive sets and direct peer shows for market analysis.
- Generate recommendation lists suggesting what a listener should hear next.
- Identify comparable podcasts to support sponsor pitches and advertising rate benchmarks.
- Build targeted guest outreach lists based on peer shows in the same topic domain.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Pass basis to attach, per result, the signals behind the pairing: content similarity, shared topics, shared guests by name, same publisher, shared sponsors. |
| `min_score` | number | No | Only results at or above this fused score; the band field is the recommended way to filter. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `publishing_status` | string | No | Only active (episode in the last 90 days) or dormant shows. |
| `suitability_tier` | string | No | Only shows whose latest brand-suitability assessment is this IAB Tech Lab tier. Shows never assessed are excluded when set. |
| `min_popularity` | number | No | Only shows at or above this popularity percentile. |
| `exclude_same_publisher` | boolean | No | Drop shows from the source show's own publisher. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a02e41e9d71994c14a1cc5a358236fb06db069baabdda24927d3ffa96dab32dd",
      "capability": "podcasts/show/related",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "akwNc8AnKt3",
      "feedbackToken": "v1.WyJhMDJlNDFlOWQ3MTk5NGMxNGExY2M1YTM1ODIzNmZiMDZkYjA2OWJhYWJkZGEyNDkyN2QzZmZhOTZkYWIzMmRkIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L3JlbGF0ZWQiLDE3OTcxODA5MDZd.E...",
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
      "providerRequestId": "40977e88-2918-4e7b-a326-00e4cb26074b"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List of platform execution responses for the requested capability. |
| `alexandria[].alexandriaId` | Unique internal identifier for this execution event. |
| `alexandria[].capability` | The specific capability name invoked, here podcasts/show/related. |
| `alexandria[].error` | Error details object returned when a show cannot be located or processed. |
| `alexandria[].error.code` | Machine-readable error classification string, such as not_found. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed. |
| `alexandria[].error.status` | HTTP status code associated with the error, such as 404. |
| `alexandria[].feedbackToken` | Opaque token used to provide tracing or feedback for the execution. |
| `alexandria[].providerRequestId` | Unique request identifier generated by the upstream data provider. |

### Notes

- The id parameter requires an exact Particle ID, numeric Apple collection ID, or slug sourced directly from responses like [particle/podcasts-search](/apis/particle/podcasts-search); constructed slugs return a 404 error.
- Use the categorical band value (strong, moderate, weak) to branch your application logic rather than filtering against raw similarity scores.
- Pagination is handled via an opaque cursor token, which must be submitted alongside the identical filtering parameters used in the initial request.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-related.json`](../../../catalog/models/particle/podcasts-show-related.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-related
