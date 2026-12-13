# Particle Podcasts Show Ratings Summary API: pricing, parameters and code examples

`particle/podcasts-show-ratings-summary` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for a show's average rating and count per storefront, plus the combined figure and what recent reviews say in aggregate.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-ratings-summary", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-ratings-summary', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-ratings-summary", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-ratings-summary", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-ratings-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The Particle Podcasts Show Ratings Summary API returns rating counts, average ratings broken down by platform and locale, and an aggregated roll-up with an optional narrative sentiment summary of recent reviews. It requires a valid podcast identifier supplied as a slug, a Particle ID, or an Apple collection ID. Slugs and identifiers should be retrieved from search endpoints rather than manually constructed.

### Use cases

- Displaying combined and storefront-specific star ratings on a podcast directory page.
- Evaluating aggregate audience reception and sentiment for show sponsorship assessments.
- Benchmarking how a podcast performs across different geographic storefronts and platforms.
- Generating automated reports that track show ratings and listener sentiment summaries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-ratings-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4a486305d37ed432312afdb71602e8ae36df064432ec56cd734c40b0b2c13813",
      "capability": "podcasts/show/ratings-summary",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "a58BlfPqcV2",
      "feedbackToken": "v1.WyI0YTQ4NjMwNWQzN2VkNDMyMzEyYWZkYjcxNjAyZThhZTM2ZGYwNjQ0MzJlYzU2Y2Q3MzRjNDBiMGIyYzEzODEzIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L3JhdGluZ3Mtc3VtbWFyeSIsMTc5Nz...",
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
      "providerRequestId": "abe025e0-a506-497a-966c-847651b0f026"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the capability execution results or error details for the requested query. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to this specific execution request. |
| `alexandria[].capability` | The capability or endpoint executed, here 'podcasts/show/ratings-summary'. |
| `alexandria[].error` | Error container object populated when the requested podcast record cannot be resolved. |
| `alexandria[].error.code` | Machine-readable error code identifying the failure reason, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed and how to locate a valid ID. |
| `alexandria[].error.status` | HTTP-equivalent numeric status code indicating the outcome, such as 404. |
| `alexandria[].feedbackRef` | Short tracking reference string used to correlate issues with feedback systems. |
| `alexandria[].provider` | The upstream provider name executing the data retrieval, returned as 'particle'. |
| `alexandria[].providerRequestId` | UUID assigned by the underlying provider to trace the query execution. |

### Notes

- The `id` parameter accepts a Particle ID, a numeric Apple collection ID, or a verified show slug; manually constructed slugs will fail with a 404 error.
- Obtain valid IDs and slugs by first querying [particle/podcasts-search](/apis/particle/podcasts-search).
- For individual rating breakdown entries or detailed listing feeds, see [particle/podcasts-show-ratings](/apis/particle/podcasts-show-ratings).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-ratings-summary.json`](../../../catalog/models/particle/podcasts-show-ratings-summary.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-ratings-summary
