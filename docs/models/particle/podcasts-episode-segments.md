# Particle Podcasts Episode Segments API: pricing, parameters and code examples

`particle/podcasts-episode-segments` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to see the structure of an episode and pick the section to read: which time ranges are ads to skip, where the interview starts, what each discussion covers.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-segments", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-segments', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-segments", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-segments", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Returns ordered, AI-identified segments for a podcast episode, including intros, ad reads, topic discussions, interviews, and outros. It requires an episode identifier or slug, such as an ID obtained from an episode search or listing endpoint. Callers can optionally specify pagination parameters like limit and cursor.

### Use cases

- Identify ad break timestamps to allow listeners to skip sponsor reads.
- Locate the exact starting timestamp of an interview segment within a full episode.
- Index episode sections by topic to let users jump directly to specific discussions.
- Map segment boundaries before calling segment-specific transcript endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-segments" \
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
      "alexandriaId": "c4084653f9160b67eb715ab4bcbb192f6590b9e9b029f619c39dbc1be31bc079",
      "capability": "podcasts/episode/segments",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "argRa22Zm1t",
      "feedbackToken": "v1.WyJjNDA4NDY1M2Y5MTYwYjY3ZWI3MTVhYjRiY2JiMTkyZjY1OTBiOWU5YjAyOWY2MTljMzlkYmMxYmUzMWJjMDc5IiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlL3NlZ21lbnRzIiwxNzk3MTgwOT...",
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
      "providerRequestId": "aa380f8d-beae-417e-a367-fbcc7f72a6f6"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider execution wrappers containing response payloads or error details. |
| `alexandria[].alexandriaId` | Internal tracking hash representing the unique request execution. |
| `alexandria[].capability` | The specific capability string that was called, such as podcasts/episode/segments. |
| `alexandria[].error.code` | Machine-readable status string returned when the request fails, such as not_found. |
| `alexandria[].error.message` | Human-readable explanation of why the operation failed. |
| `alexandria[].error.status` | Standard HTTP status code integer representing the error, such as 404. |
| `alexandria[].provider` | Identifies the data provider fulfilling the request, such as particle. |
| `alexandria[].providerRequestId` | UUID assigned by the upstream provider for request tracking. |

### Notes

- The id parameter requires an episode ID or episode slug; passing a podcast or show slug will return a 404 not_found error.
- Omit the limit parameter to return all segments for the episode at once.
- Use the cursor parameter alongside identical query parameters to retrieve subsequent pages.
- Retrieve the actual text of a identified segment using [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript) or search for episodes first using [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-segments.json`](../../../catalog/models/particle/podcasts-episode-segments.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-segments
