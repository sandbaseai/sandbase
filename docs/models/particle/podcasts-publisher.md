# Particle Podcasts Publisher API: pricing, parameters and code examples

`particle/podcasts-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to go from a show's publisher reference to the network record.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-publisher", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-publisher', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-publisher", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-publisher", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

The Particle Podcasts Publisher API returns publisher network details including its identifier, slug, name, and total catalogue size. It requires a valid publisher slug or identifier as input.

### Use cases

- Resolving publisher metadata from a publisher ID found on a podcast record.
- Checking the total catalogue size of a specific podcast publishing network.
- Verifying publisher names and canonical slugs before fetching their show directories.
- Looking up network details to connect podcast data with publisher analytics endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "631397e9a111e69b1288acb66c277d62bb3b562d7b3cc86fa94d0f4c7f3b4b06",
      "capability": "podcasts/publisher",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "avz5ni1q_aY",
      "feedbackToken": "v1.WyI2MzEzOTdlOWExMTFlNjliMTI4OGFjYjY2YzI3N2Q2MmJiM2I1NjJkN2IzY2M4NmZhOTRkMGY0YzdmM2I0YjA2IiwicGFydGljbGUiLCJwb2RjYXN0cy9wdWJsaXNoZXIiLDE3OTcxODA5MDhd.PNpB-...",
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
      "providerRequestId": "38699f56-9451-4f21-8d46-780b08648243"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List of capability execution objects returned by the API platform. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the specific API query transaction. |
| `alexandria[].capability` | The capability path invoked for this operation, here 'podcasts/publisher'. |
| `alexandria[].error.code` | String code indicating the nature of the error, such as 'not_found'. |
| `alexandria[].error.message` | Plain-text description of the error explaining why the lookup failed. |
| `alexandria[].error.status` | HTTP status code integer representing the error, such as 404. |
| `alexandria[].feedbackRef` | Short tracking string used for logging and feedback reporting. |
| `alexandria[].feedbackToken` | Encoded token string associated with the specific request for diagnostic follow-up. |
| `alexandria[].provider` | Name of the upstream data provider handling the request. |
| `alexandria[].providerRequestId` | UUID assigned to the transaction by the upstream provider. |

### Notes

- The 'id' parameter accepts either a string ID or a slug such as 'iheartpodcasts' or 'bbc-radio-4'.
- To retrieve the individual shows associated with a publisher, pass the publisher ID to [particle/podcasts-publisher-shows](/apis/particle/podcasts-publisher-shows).
- Valid publisher IDs and slugs can be acquired in bulk using [particle/podcasts-publishers](/apis/particle/podcasts-publishers) or extracted from podcast records.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-publisher.json`](../../../catalog/models/particle/podcasts-publisher.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-publisher
