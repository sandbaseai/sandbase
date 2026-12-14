# Particle Podcasts Lookup API: pricing, parameters and code examples

`particle/podcasts-lookup` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use when you already hold an Apple collection id, Spotify show id, YouTube channel id or RSS feed URL and need the Particle podcast deterministically.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-lookup", "platform": "apple", "identifier": "1200361736"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-lookup', {'platform': 'apple', 'identifier': '1200361736'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-lookup", {
  "platform": "apple",
  "identifier": "1200361736"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-lookup", sandbase.Params{
	"platform": "apple",
	"identifier": "1200361736",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `platform` | string | yes | The identifier's platform: apple (alias itunes), spotify, youtube, any slug reported by podcasts/show/external-links, or rss to match a feed URL.  |
| `identifier` | string | yes | One or more platform-native identifiers, comma-separated, up to 100 per call.  |

## Details

The Particle Podcasts Lookup API maps external platform identifiers or RSS feed URLs to Particle podcast entities. It requires a target platform type along with one or more comma-separated platform-native identifiers. The endpoint returns one match object per identifier provided.

### Use cases

- Resolving an Apple Podcasts collection ID to an internal Particle podcast ID.
- Mapping Spotify show identifiers in a media database to Particle podcast profiles.
- Importing shows in bulk using direct RSS feed URLs.
- Checking which YouTube channel IDs currently match podcasts indexed in the Particle database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "apple", "identifier": "1200361736"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | The identifier's platform: apple (alias itunes), spotify, youtube, any slug reported by podcasts/show/external-links, or rss to match a feed URL. |
| `identifier` | string | Yes | One or more platform-native identifiers, comma-separated, up to 100 per call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "identifier": "1200361736",
      "podcast": {
        "id": "1T88vwYCcGD71j6IkLI3SQ",
        "image_url": "https://cdn.particle.pro/url/media/304b84f0-07b0-5265-b6b7-da5cf5aeb56e/379b8d1e88f8ce672addc53d842e9bb358aa77187c9613ef47e58803e738d14c",
        "popularity": 1,
        "slug": "the-daily",
        "title": "The Daily"
      }
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[]` | List containing one resolution object for each identifier submitted in the request. |
| `results[].identifier` | The exact platform-native identifier or feed URL echoed back from the request input. |
| `results[].podcast` | Matched podcast object; this field is omitted if the identifier could not be resolved. |
| `results[].podcast.id` | Unique Particle identifier for the matched podcast show. |
| `results[].podcast.image_url` | Direct HTTPS URL to the podcast cover artwork image. |
| `results[].podcast.popularity` | Numeric popularity rank or metric assigned to the podcast show. |
| `results[].podcast.slug` | URL-friendly string identifier representing the podcast title. |
| `results[].podcast.title` | Full display title of the matched podcast show. |

### Notes

- Accepts up to 100 platform-native identifiers per request, passed as a comma-separated string.
- Supported platforms include apple (or itunes), spotify, youtube, rss, or any external link slug supported by [particle/podcasts-show-external-links](/apis/particle/podcasts-show-external-links).
- If an identifier fails to resolve, the result entry will include the identifier field but omit the podcast object.
- To find podcasts by title or keyword instead of platform ID, use [particle/podcasts-search](/apis/particle/podcasts-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-lookup.json`](../../../catalog/models/particle/podcasts-lookup.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-lookup
