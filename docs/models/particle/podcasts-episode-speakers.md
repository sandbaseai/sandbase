# Particle Podcasts Episode Speakers API: pricing, parameters and code examples

`particle/podcasts-episode-speakers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use to find who was on an episode and in what role, with the person slug to follow into people/profile or people/guest.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-speakers", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-speakers', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-speakers", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-speakers", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-speakers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `role` | string |  | Speaker roles to include, comma-separated and case-insensitive. Defaults to host,guest,panelist,correspondent; add advertiser for sponsor reads, soundbite_speaker for played clips, narrator or announcer for scripted…  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API retrieves identified speakers from a podcast episode along with their roles and speaking time. It requires a specific episode ID or slug, with optional parameters to filter by role, limit results, or page through records.

### Use cases

- List all hosts, guests, and panelists who appeared on a specific episode.
- Identify which speakers read sponsor messages by requesting the advertiser role.
- Measure the relative airtime distribution among participants in an episode.
- Extract person identifiers to look up comprehensive speaker profiles in downstream APIs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-speakers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `role` | string | No | Speaker roles to include, comma-separated and case-insensitive. Defaults to host,guest,panelist,correspondent; add advertiser for sponsor reads, soundbite_speaker for played clips, narrator or announcer for scripted voices. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "cc0aed0ad540efe00b69543ec74c95cb56d427caf7ede9654e27d115772eb11f",
      "capability": "podcasts/episode/speakers",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "alZu2szQ2zr",
      "feedbackToken": "v1.WyJjYzBhZWQwYWQ1NDBlZmUwMGI2OTU0M2VjNzRjOTVjYjU2ZDQyN2NhZjdlZGU5NjU0ZTI3ZDExNTc3MmViMTFmIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2RlL3NwZWFrZXJzIiwxNzk3MTgwOT...",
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
      "providerRequestId": "eacc584d-9801-41b8-9a09-66155932a342"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects returned for the requested episode lookup. |
| `alexandria[].alexandriaId` | Unique hex-encoded hash identifier for the query execution. |
| `alexandria[].capability` | Name of the API operation that was executed, such as podcasts/episode/speakers. |
| `alexandria[].error.code` | Short machine-readable error string, such as not_found when an ID does not exist. |
| `alexandria[].error.message` | Plain text explanation of why the request failed and how to correct it. |
| `alexandria[].error.status` | Standard HTTP status code corresponding to the error, such as 404. |
| `alexandria[].feedbackRef` | Reference key used to track and submit issue feedback for this specific call. |
| `alexandria[].feedbackToken` | Signed token required when submitting feedback or reporting missing data for this call. |
| `alexandria[].provider` | Identifier of the data provider that serviced the request. |

### Notes

- Requires a valid episode identifier; a podcast show slug cannot be used as an episode ID. You can find episode IDs via [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- The role parameter defaults to host, guest, panelist, and correspondent; pass advertiser to see sponsor reads, or soundbite_speaker for played audio clips.
- Speaker slugs returned in successful responses can be looked up directly in [particle/people-profile](/apis/particle/people-profile) or [particle/people-guest](/apis/particle/people-guest).
- Omit the limit parameter to return all speakers at once, or use limit alongside cursor for paginated responses.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-speakers.json`](../../../catalog/models/particle/podcasts-episode-speakers.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-speakers
