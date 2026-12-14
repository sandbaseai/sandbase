# Particle Podcasts Episodes Lookup API: pricing, parameters and code examples

`particle/podcasts-episodes-lookup` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use when you hold a Spotify or Apple Podcasts episode link, a platform episode id, or an RSS guid and need the Particle episode id to read its transcript.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episodes-lookup", "identifier": "4rOoJ6Egrf8K2IrywzwOMk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episodes-lookup', {'identifier': '4rOoJ6Egrf8K2IrywzwOMk'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episodes-lookup", {
  "identifier": "4rOoJ6Egrf8K2IrywzwOMk"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episodes-lookup", sandbase.Params{
	"identifier": "4rOoJ6Egrf8K2IrywzwOMk",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episodes-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `platform` | string |  | Kind of identifier, needed for bare ids and optional when every identifier is a link: apple (alias itunes) for Apple Podcasts episode ids, spotify for Spotify episode ids, youtube for video ids, guid for the RSS guid,…  |
| `identifier` | string | yes | One or more identifiers or links, comma-separated, up to 100. Spotify (open.spotify.com/episode/... or a spotify:episode: URI) and Apple Podcasts episode links are resolved by the platform they point to and may be…  |

## Details

This API matches external podcast episode identifiers or web links to Particle episode records. It requires one or more comma-separated links or IDs from services like Spotify, Apple Podcasts, YouTube, or RSS feeds, alongside an optional platform parameter for bare IDs. The response returns one result per submitted identifier, indicating whether a match was found and if its transcript is available.

### Use cases

- Convert Spotify or Apple Podcasts episode links into Particle episode IDs.
- Check whether an episode transcript is already transcribed or needs to be requested.
- Match RSS feed GUIDs directly to Particle episode records.
- Resolve bare platform IDs from hosting providers such as Megaphone, Omny, Acast, or Art19.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episodes-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "spotify", "identifier": "4rOoJ6Egrf8K2IrywzwOMk"}'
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
  "results": [
    {
      "identifier": "4rOoJ6Egrf8K2IrywzwOMk"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results` | List containing resolution results for each supplied identifier. |
| `results[].identifier` | The exact identifier, link, or URI provided in the request. |

### Notes

- You can submit up to 100 comma-separated identifiers or links in a single request.
- The platform parameter is required for bare IDs, but optional when every item in the request is a full Spotify or Apple Podcasts URL.
- Unresolved identifiers still return inside results, but contain only the identifier property without an episode object.
- Use the resolved episode ID with [particle/podcasts-transcript](/apis/particle/podcasts-transcript) to retrieve the transcript text or [particle/podcasts-episode](/apis/particle/podcasts-episode) to fetch full episode metadata.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-lookup.json`](../../../catalog/models/particle/podcasts-episodes-lookup.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-lookup
