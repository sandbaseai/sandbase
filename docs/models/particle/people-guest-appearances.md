# Particle People Guest Appearances API: pricing, parameters and code examples

`particle/people-guest-appearances` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for where someone has appeared, episode by episode, to read what they said: take episode.id to podcasts/transcript with speaker set to their name.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest-appearances", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-appearances', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-appearances", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-appearances", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest-appearances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `topic_id` | string |  | Only appearances on episodes under this topic.  |
| `podcast_id` | string |  | Only appearances on one show.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |
| `min_speaking_seconds` | number |  | Only appearances with at least this much identified speaking time.  |
| `suitability_tier_max` | string |  | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier.  |

## Details

This endpoint returns a chronological list of podcast episodes where a specified person appeared as a guest, ordered from most recent to oldest. It details the podcast show, identified guest speaking time, and content suitability or bias evaluations. Requests require a person slug or identifier, with optional filters for date ranges, topic, podcast show, and minimum speaking duration.

### Use cases

- Compile an archive of every podcast episode where an executive or public figure appeared as a guest.
- Obtain episode identifiers to retrieve verbatim quotes using the podcast transcript endpoint.
- Filter guest appearances by minimum speaking time to exclude brief cameo mentions or panel introductions.
- Evaluate a guest's media history against brand-suitability tiers before booking or partnership commitments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-appearances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `podcast_id` | string | No | Only appearances on one show. |
| `topic_id` | string | No | Only appearances on episodes under this topic. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `suitability_tier_max` | string | No | Only appearances on podcasts at or below this IAB Tech Lab brand-suitability tier. |
| `min_speaking_seconds` | number | No | Only appearances with at least this much identified speaking time. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "667b7ee9b6efeec191150e5f65a8ba00e56cd35fce11a3662e7680a34dc507bb",
      "capability": "people/guest/appearances",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aRySsAwS0ot",
      "feedbackToken": "v1.WyI2NjdiN2VlOWI2ZWZlZWMxOTExNTBlNWY2NWE4YmEwMGU1NmNkMzVmY2UxMWEzNjYyZTc2ODBhMzRkYzUwN2JiIiwicGFydGljbGUiLCJwZW9wbGUvZ3Vlc3QvYXBwZWFyYW5jZXMiLDE3OTcxODA5Mj...",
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
      "providerRequestId": "6c70f604-0ebd-4103-a8cb-eb6098c6668e"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the capability execution response records and request metadata. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution record. |
| `alexandria[].capability` | The endpoint capability invoked, set to people/guest/appearances. |
| `alexandria[].error.code` | Machine-readable error code string returned when a record cannot be found or processed. |
| `alexandria[].error.message` | Human-readable description explaining the error and suggested resolution. |
| `alexandria[].error.status` | HTTP-style integer status code corresponding to the error. |
| `alexandria[].providerRequestId` | UUID assigned to trace the request within the provider infrastructure. |

### Notes

- Requests require a valid person slug or entity ID; unresolvable identifiers return a 404 not_found error.
- Pagination is controlled using the cursor parameter returned on multi-page responses; keep all other filter parameters identical between pages.
- Filter returned appearances by identified dialogue duration using min_speaking_seconds or restrict output to brand-safe shows with suitability_tier_max.
- Pass returned episode IDs to [particle/podcasts-transcript](/apis/particle/podcasts-transcript) with the speaker's name to isolate and read their quotes.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-appearances.json`](../../../catalog/models/particle/people-guest-appearances.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-appearances
