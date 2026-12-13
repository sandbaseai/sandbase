# Particle People Show Recommended Guests API: pricing, parameters and code examples

`particle/people-show-recommended-guests` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use as a booking pipeline for a show: guests its peers chose that it has not had yet.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-show-recommended-guests", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-show-recommended-guests', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-show-recommended-guests", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-show-recommended-guests", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-show-recommended-guests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommended guest, the related shows that booked them.  |

## Details

This API returns recommended guests who have appeared on related podcasts but have never appeared on the specified show. Recommendations are ranked by the relatedness of the shows they appeared on and their booking count across independent publishers, excluding circuit regulars. It requires a show identifier and supports options for attaching originating shows and cursor pagination.

### Use cases

- Building a guest booking pipeline for a podcast using guests vetted by similar shows.
- Identifying rising subject-matter experts who have not yet reached universal podcast circuit saturation.
- Benchmarking guest overlap and discovery against peer podcasts in the same category.
- Automating outreach lists with references to the specific related shows where a candidate previously guested.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-show-recommended-guests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Pass via to attach, per recommended guest, the related shows that booked them. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "59bb7b4053c5863b32e1254fcb72e1201dbd08ce03c619f02717a71deda200db",
      "capability": "people/show-recommended-guests",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "ajlOI6Q5MxF",
      "feedbackToken": "v1.WyI1OWJiN2I0MDUzYzU4NjNiMzJlMTI1NGZjYjcyZTEyMDFkYmQwOGNlMDNjNjE5ZjAyNzE3YTcxZGVkYTIwMGRiIiwicGFydGljbGUiLCJwZW9wbGUvc2hvdy1yZWNvbW1lbmRlZC1ndWVzdHMiLDE3OT...",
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
      "providerRequestId": "47525fd8-1a0c-40b2-b70b-13e640eea78d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier representing this execution entry. |
| `alexandria[].capability` | The capability name of the endpoint that was executed. |
| `alexandria[].provider` | The name of the upstream service provider processing the request. |
| `alexandria[].providerRequestId` | The UUID assigned to the query by the provider. |
| `alexandria[].feedbackRef` | A short reference string used when submitting feedback or reporting issues with the call. |
| `alexandria[].error.code` | Machine-readable error code describing why the request did not return data. |
| `alexandria[].error.message` | Detailed message explaining the error and troubleshooting steps. |
| `alexandria[].error.status` | Standard HTTP status code associated with the capability execution result. |

### Notes

- The `id` parameter requires a verified Particle slug, Particle ID, or numeric Apple collection ID; manually constructed slugs return a 404 error and should be resolved using [particle/podcasts-search](/apis/particle/podcasts-search).
- Pass `include="via"` in the request to attach the specific related shows that previously booked each recommended guest.
- Pagination is handled via the opaque `cursor` parameter returned from prior pages alongside an optional `limit` to control batch size.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-show-recommended-guests.json`](../../../catalog/models/particle/people-show-recommended-guests.json) · Store page: https://www.sandbase.ai/model/particle/people-show-recommended-guests
