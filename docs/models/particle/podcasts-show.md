# Particle Podcasts Show API: pricing, parameters and code examples

`particle/podcasts-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use when a search or an episode record gave you a podcast id and the full show record is needed, including the publisher to go up to and the slug every other show capability takes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `include` | string |  | Optional sections, comma-separated: related (five most related shows), recommended_guests (five bookable guests), recommended_sponsors (five prospective advertisers; premium-grade).  |
| `topic_limit` | number |  | How many aggregated topics to return; 0 for none.  |

## Details

The Particle Podcasts Show API returns detailed profile data for a single podcast, including metadata such as title, slug, publisher, language, episode count, popularity metrics, aggregated topics, format profiles, and bias or suitability tiers. It requires a valid podcast identifier, such as a Particle id, verified slug, or Apple collection ID, and supports optional flags to limit topics or append related shows, recommended guests, and sponsor data.

### Use cases

- Retrieve complete show metadata and canonical slugs after obtaining an ID from a search response.
- Identify the publisher of a podcast to navigate to publisher-level analytics.
- Evaluate brand safety and editorial positioning using the show's suitability and bias tiers.
- Fetch prospective sponsors and bookable guest recommendations for a specific show profile.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `topic_limit` | number | No | How many aggregated topics to return; 0 for none. |
| `include` | string | No | Optional sections, comma-separated: related (five most related shows), recommended_guests (five bookable guests), recommended_sponsors (five prospective advertisers; premium-grade). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7a0c367ffe4c5c812ca93f905d9c03e1b40d96d0b3db08690daaaf4fb860266a",
      "capability": "podcasts/show",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aS1oqn0O1Wb",
      "feedbackToken": "v1.WyI3YTBjMzY3ZmZlNGM1YzgxMmNhOTNmOTA1ZDljMDNlMWI0MGQ5NmQwYjNkYjA4NjkwZGFhYWY0ZmI4NjAyNjZhIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93IiwxNzk3MTgwOTA1XQ.e_JWez0cZgR...",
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
      "providerRequestId": "bc2fdfcf-47ff-466a-b423-e4414d90c76f"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | An array containing the provider response execution status, records, or error objects. |
| `alexandria[].alexandriaId` | The unique internal tracking identifier string assigned to this execution. |
| `alexandria[].capability` | The name of the capability executed, represented as a string path such as 'podcasts/show'. |
| `alexandria[].error.code` | A machine-readable string identifying the error category, such as 'not_found'. |
| `alexandria[].error.message` | A descriptive plain-text explanation of the error and instructions for resolution. |
| `alexandria[].error.status` | The HTTP-style numeric status code representing the error state, such as 404. |
| `alexandria[].feedbackRef` | A short alphanumeric reference token used for query tracking and feedback submission. |
| `alexandria[].providerRequestId` | The UUID string assigned to the request by the underlying data provider. |

### Notes

- Slugs must be retrieved directly from previous responses, such as from [particle/podcasts-search](/apis/particle/podcasts-search); manually constructing a slug returns a 404 not_found error.
- The 'id' parameter accepts a verified slug, an internal Particle ID, or an Apple numeric collection ID.
- The 'include' parameter accepts a comma-separated list of optional blocks: 'related', 'recommended_guests', and 'recommended_sponsors'.
- Aggregated topics can be capped or excluded entirely by passing a numeric value to 'topic_limit' (set to 0 to omit topics).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show.json`](../../../catalog/models/particle/podcasts-show.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show
