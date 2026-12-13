# Particle Podcasts Show Format API: pricing, parameters and code examples

`particle/podcasts-show-format` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for the exact rates and distributions behind a show's format: how often it has guests, how long episodes run, how often it posts and on which days.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-format", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-format', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-format", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-format", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-format` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

This API returns formatting statistics for a podcast show, including guest and panel rates, episode duration percentiles, release cadence, publication day distributions, and ad or video presence. It accepts a single show identifier such as a platform slug, Particle ID, or Apple collection ID. If metrics have not yet been generated for the show, the endpoint returns a 404 status.

### Use cases

- Determine whether a show relies primarily on guest interviews, panel discussions, or solo hosts.
- Evaluate typical episode runtimes and duration distributions across a show's catalog.
- Inspect publishing frequency and day-of-week release histograms to understand release patterns.
- Verify the presence of video recordings and advertisements across episode samples.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-format" \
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
      "alexandriaId": "cc47bba2b0aa1dc6c518cf15c0e51f6cc6b4fd2b7ede66b568433c6eeb5896ff",
      "capability": "podcasts/show/format",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aJF7nrPGrGI",
      "feedbackToken": "v1.WyJjYzQ3YmJhMmIwYWExZGM2YzUxOGNmMTVjMGU1MWY2Y2M2YjRmZDJiN2VkZTY2YjU2ODQzM2M2ZWViNTg5NmZmIiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L2Zvcm1hdCIsMTc5NzE4MDkwNl0.1M...",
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
      "providerRequestId": "f7e6133e-98c5-4a8f-9685-a5917e56b787"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request envelope. |
| `alexandria[].capability` | The capability executed by the provider, matching podcasts/show/format. |
| `alexandria[].error.code` | Machine-readable error identifier indicating why data was not returned, such as not_found. |
| `alexandria[].error.message` | Detailed description explaining the error condition and resolution steps. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 404. |
| `alexandria[].provider` | Name of the service provider that resolved the request. |
| `alexandria[].providerRequestId` | Provider-specific UUID assigned to the query. |

### Notes

- The id parameter accepts a valid podcast slug, a Particle ID, or an Apple collection ID; slugs must be retrieved from query endpoints rather than constructed manually.
- When a show exists but format metrics have not yet been computed, the response yields a 404 status code.
- Valid podcast identifiers and slugs can be located using [particle/podcasts-search](/apis/particle/podcasts-search) or inspected via [particle/podcasts-show](/apis/particle/podcasts-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-format.json`](../../../catalog/models/particle/podcasts-show-format.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-format
