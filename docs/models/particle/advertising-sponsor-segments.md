# Particle Advertising Sponsor Segments API: pricing, parameters and code examples

`particle/advertising-sponsor-segments` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to read the actual ad reads for a sponsor, then podcasts/segment/transcript for the words of one.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-segments", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-segments', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-segments", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-segments", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only ads on one show, by slug, id or Apple collection id.  |

## Details

Returns individual podcast ad read segments attributed to a specific sponsor, ordered newest first with network promos excluded. It requires a sponsor identifier, company slug, domain, or company ID. Results can be filtered by specific podcast shows and episode publication date ranges.

### Use cases

- Track all recent ad placements run across podcast shows by a target sponsor.
- Identify individual ad read segment IDs to retrieve their spoken text via [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript).
- Monitor a sponsor's campaign frequency and timeline on a specific podcast show.
- Audit competitor advertising presence and placement timing across historical date ranges.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `podcast_id` | string | No | Only ads on one show, by slug, id or Apple collection id. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "50e5e7e5cfd47afc80597908d3eb2473f6fe62623ebba56458d1ea38a2ef83c5",
      "capability": "advertising/sponsor/segments",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aU2yXeE-oXO",
      "feedbackToken": "v1.WyI1MGU1ZTdlNWNmZDQ3YWZjODA1OTc5MDhkM2ViMjQ3M2Y2ZmU2MjYyM2ViYmE1NjQ1OGQxZWEzOGEyZWY4M2M1IiwicGFydGljbGUiLCJhZHZlcnRpc2luZy9zcG9uc29yL3NlZ21lbnRzIiwxNzk3MT...",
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
      "providerRequestId": "867f85b5-4bf7-4325-80f3-6c086dc57053"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of result objects or status envelopes returned for the query. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for this specific request. |
| `alexandria[].capability` | The API capability name that processed the request, such as 'advertising/sponsor/segments'. |
| `alexandria[].error.code` | Error code string, such as 'not_found', indicating why the lookup did not return segment records. |
| `alexandria[].error.message` | Human-readable explanation of the error and guidance on finding valid identifiers. |
| `alexandria[].error.status` | HTTP status code integer associated with the error response, such as 404. |
| `alexandria[].feedbackToken` | Cryptographic token string used to submit feedback or report issues for this query. |
| `alexandria[].provider` | The downstream data engine or provider that handled the segment query. |

### Notes

- Accepts a sponsor ID, company slug, domain, or company ID via `id`; using a company reference aggregates segments across all associated sponsors.
- Filter publication periods using ISO 8601 strings in `since` and `until`, where a bare date spans the entire UTC day.
- Supports pagination via `cursor` and allows controlling page volume with `limit` (defaulting up to 25).
- Pair segment IDs returned by this endpoint with [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript) to read the full verbatim ad copy.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor-segments.json`](../../../catalog/models/particle/advertising-sponsor-segments.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-segments
