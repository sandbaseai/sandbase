# Particle Podcasts Episodes Lookup API: pricing, parameters and code examples

`particle/podcasts-episodes-lookup` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Use when you hold a Spotify or Apple Podcasts episode link, a platform episode id, or an RSS guid and need the Particle episode id to read its transcript.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-lookup", "identifier": "<identifier>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-lookup', {'identifier': '<identifier>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-lookup", {
  "identifier": "<identifier>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-lookup", sandbase.Params{
	"identifier": "<identifier>",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `platform` | string |  | Kind of identifier, needed for bare ids and optional when every identifier is a link: apple (alias itunes) for Apple Podcasts episode ids, spotify for Spotify episode ids, youtube for video ids, guid for the RSS guid,…  |
| `identifier` | string | yes | One or more identifiers or links, comma-separated, up to 100. Spotify (open.spotify.com/episode/... or a spotify:episode: URI) and Apple Podcasts episode links are resolved by the platform they point to and may be…  |

## Details

This API maps external platform identifiers, episode links, and RSS GUIDs to Particle episode identifiers. It requires the identifier string and, when using bare IDs rather than URLs, the corresponding platform parameter. The returned records confirm transcript availability status and provide the episode ID needed for downstream endpoints.

### Use cases

- Resolve Spotify or Apple Podcasts episode URLs into Particle IDs to fetch transcripts with particle/podcasts-transcript.
- Check whether an episode's transcript is already available or if it must be requested.
- Look up podcast episodes in bulk using hosting platform IDs from Omny, Megaphone, Acast, or Art19.
- Match podcast feed items directly by their exact RSS GUID string.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "<identifier>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | No | Kind of identifier, needed for bare ids and optional when every identifier is a link: apple (alias itunes) for Apple Podcasts episode ids, spotify for Spotify episode ids, youtube for video ids, guid for the RSS guid, podcastindex, or the hosting platforms megaphone, omny, acast and art19. |
| `identifier` | string | Yes | One or more identifiers or links, comma-separated, up to 100. Spotify (open.spotify.com/episode/... or a spotify:episode: URI) and Apple Podcasts episode links are resolved by the platform they point to and may be mixed in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "83834d218e089a5b2bce03a602fe6f995f8a6af6825788c3c865b2c799950b0f",
      "capability": "podcasts/episodes/lookup",
      "error": {
        "code": "invalid_option",
        "message": "platform is required for an identifier that is not an episode link: <identifier>.",
        "status": 400
      },
      "feedbackRef": "actLVR0LBsr",
      "feedbackToken": "v1.WyI4MzgzNGQyMThlMDg5YTViMmJjZTAzYTYwMmZlNmY5OTVmOGE2YWY2ODI1Nzg4YzNjODY1YjJjNzk5OTUwYjBmIiwicGFydGljbGUiLCJwb2RjYXN0cy9lcGlzb2Rlcy9sb29rdXAiLDE3OTcxODA5MT...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing lookup results, statuses, or error objects for the submitted request. |
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution record for this lookup call. |
| `alexandria[].capability` | Identifies the API capability executed, set to podcasts/episodes/lookup. |
| `alexandria[].error.code` | Machine-readable error type, such as invalid_option when parameter requirements are unmet. |
| `alexandria[].error.message` | Text description explaining the reason for the error. |
| `alexandria[].error.status` | HTTP-standard numeric status code for the error. |
| `alexandria[].feedbackRef` | Alphanumeric tracking reference for tracing or reporting issues with the call. |
| `alexandria[].provider` | Namespace of the provider handling the request, typically particle. |

### Notes

- The identifier parameter accepts up to 100 comma-separated links or IDs per request.
- The platform parameter is required for bare IDs, but can be omitted if all supplied identifiers are Spotify or Apple Podcasts URLs.
- Supported platform values include apple, itunes, spotify, youtube, guid, podcastindex, megaphone, omny, acast, and art19.
- Resolved Particle episode IDs can be passed directly to [particle/podcasts-transcript](/apis/particle/podcasts-transcript) or [particle/podcasts-episode](/apis/particle/podcasts-episode).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-lookup.json`](../../../catalog/models/particle/podcasts-episodes-lookup.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-lookup
