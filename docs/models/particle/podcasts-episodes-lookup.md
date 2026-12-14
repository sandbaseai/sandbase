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

One result per identifier passed, echoing it beside the matched episode, whose transcript_status says whether its transcript can be read yet. An unresolved identifier has no episode field.

### When to use

Use when you hold a Spotify or Apple Podcasts episode link, a platform episode id, or an RSS guid and need the Particle episode id to read its transcript. A transcript_status of transcribed means the transcript can be read now; requestable means it has not been transcribed yet. Guids match exactly as supplied.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "identifier": "<identifier>",
      "episode": {},
      "episode.id": "<episode.id>",
      "episode.transcript_status": "<episode.transcript_status>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episodes-lookup.json`](../../../catalog/models/particle/podcasts-episodes-lookup.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episodes-lookup
