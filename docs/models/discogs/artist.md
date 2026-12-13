# Discogs Artist API: pricing, parameters and code examples

`discogs/artist` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for people), external URLs and images.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/artist", "artist_id": "3840"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/artist', {'artist_id': '3840'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/artist", {
  "artist_id": "3840"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/artist", sandbase.Params{
	"artist_id": "3840",
})
```

Same call via the path form: `POST /v1/api/discogs/artist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `artist_id` | string | yes | Discogs artist ID from search or a release's artists list, or from a discogs.com/artist/<id> URL.  |

## Details

One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for people), external URLs and images.

### When to use

One Discogs artist or group by artist ID: name, real name, profile text, name variations, aliases, members (for groups) or groups (for people), external URLs and images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/artist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "3840"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | Yes | Discogs artist ID from search or a release's artists list, or from a discogs.com/artist/<id> URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "acb2879738595902454db31dcf0ea1f23c8d52411a0b197896d92085f3d04b46",
      "capability": "releases/artist",
      "error": {
        "code": "upstream_blocked",
        "message": "The data source blocked the request.",
        "status": 403
      },
      "feedbackRef": "awNjxYWzRrm",
      "feedbackToken": "v1.WyJhY2IyODc5NzM4NTk1OTAyNDU0ZGIzMWRjZjBlYTFmMjNjOGQ1MjQxMWEwYjE5Nzg5NmQ5MjA4NWYzZDA0YjQ2IiwiZGlzY29ncy1jb20iLCJyZWxlYXNlcy9hcnRpc3QiLDE3OTcxNjc3OTFd.s3yiZ...",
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
      "provider": "discogs-com",
      "providerRequestId": "b425bafd-2496-44a7-829c-d89f11b395b7"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Discogs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/artist.json`](../../../catalog/models/discogs/artist.json) · Store page: https://www.sandbase.ai/model/discogs/artist
