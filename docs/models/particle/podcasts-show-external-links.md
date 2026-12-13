# Particle Podcasts Show External Links API: pricing, parameters and code examples

`particle/podcasts-show-external-links` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to get a show's Apple, Spotify or YouTube ids and links, its social handles, or its website.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-external-links", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-external-links', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-external-links", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-external-links", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-external-links` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Returns all third-party presences recorded for a podcast show, including directory listings like Apple Podcasts and Spotify, video channels, social media profiles, and official websites. It requires a show identifier such as a slug, internal Particle ID, or Apple collection ID. The response provides platform-native identifiers and fully resolved destination URLs.

### Use cases

- Retrieve official Apple Podcasts and Spotify web URLs and IDs for a specific show.
- Collect social media profile handles and URLs connected to a podcast.
- Identify associated YouTube or video channels for a show.
- Obtain the primary canonical website link for a podcast series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-external-links" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "fe1f8b4b68f9f59b0e9f5751d88624d8708fc6f06797f77f9d47b067ce14b536",
      "capability": "podcasts/show/external-links",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aVcwFwJAi_E",
      "feedbackToken": "v1.WyJmZTFmOGI0YjY4ZjlmNTliMGU5ZjU3NTFkODg2MjRkODcwOGZjNmYwNjc5N2Y3N2Y5ZDQ3YjA2N2NlMTRiNTM2IiwicGFydGljbGUiLCJwb2RjYXN0cy9zaG93L2V4dGVybmFsLWxpbmtzIiwxNzk3MT...",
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
      "providerRequestId": "896cfb18-fbeb-4f36-95a2-d411c4e1d3b7"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects returned by the API provider. |
| `alexandria[].alexandriaId` | A unique hex-encoded string identifier for the execution record. |
| `alexandria[].capability` | The name of the capability executed, here 'podcasts/show/external-links'. |
| `alexandria[].provider` | The upstream data provider name, such as 'particle'. |
| `alexandria[].providerRequestId` | A UUID string assigned to trace the request within the provider's infrastructure. |
| `alexandria[].feedbackToken` | An opaque string token used to submit feedback about the data result. |
| `alexandria[].error.code` | Machine-readable error identifier string, such as 'not_found'. |
| `alexandria[].error.status` | HTTP numeric status code associated with the provider error, such as 404. |

### Notes

- The `id` parameter accepts a Particle ID, a numeric Apple collection ID, or a verified slug; manually constructed slugs will fail with a 404 error.
- Use the opaque `cursor` returned from prior pages alongside identical filters to paginate through result sets.
- To look up a podcast show starting from an external platform ID instead, use [particle/podcasts-lookup](/apis/particle/podcasts-lookup).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-external-links.json`](../../../catalog/models/particle/podcasts-show-external-links.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-external-links
