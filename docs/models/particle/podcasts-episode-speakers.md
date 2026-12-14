# Particle Podcasts Episode Speakers API: pricing, parameters and code examples

`particle/podcasts-episode-speakers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to find who was on an episode and in what role, with the person slug to follow into people/profile or people/guest.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-speakers", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-speakers', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-speakers", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-speakers", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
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

This API returns the identified speakers for a specific podcast episode, including their assigned role and cumulative speaking time. It requires an episode identifier or slug, with optional parameters to filter by role or paginate through large casts. When the limit parameter is omitted, it returns all identified speakers.

### Use cases

- Identify all hosts, guests, and panelists present on a specific podcast episode.
- Track talk time and speaking duration distribution among participants in an interview.
- Filter for advertiser roles to verify who read promotional segments or host-read ads.
- Extract speaker names to query detailed background info using [particle/people-profile](/apis/particle/people-profile).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-speakers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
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
  "data": [
    {
      "name": "James",
      "role": "HOST",
      "speaking_duration_seconds": 848.566999856
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | List of speakers identified within the specified episode. |
| `data[].name` | The identified display name of the speaker. |
| `data[].role` | The role of the participant in the episode, such as HOST, GUEST, or ADVERTISER. |
| `data[].speaking_duration_seconds` | Total active talk time for the speaker in seconds, represented as a decimal floating-point number. |
| `has_more` | Boolean indicator that is true if additional pages of speakers are available. |

### Notes

- The id field requires an episode ID or slug, such as an ID from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search); show slugs cannot be used.
- The role parameter defaults to host,guest,panelist,correspondent; roles like advertiser, soundbite_speaker, narrator, and announcer must be explicitly requested.
- Pagination uses an opaque cursor parameter, and you must pass the exact same filter arguments across paginated requests.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-speakers.json`](../../../catalog/models/particle/podcasts-episode-speakers.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-speakers
