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

This API retrieves detailed metadata for a single Discogs artist or group using their unique artist ID. It returns profile information, legal names, aliases, group affiliations, external URLs, and associated imagery. To fetch these details, pass a valid `artist_id` string in the request body.

### Use cases

- Displaying artist biographical profiles, real names, and alternate aliases on music streaming or review pages.
- Mapping band member relationships by extracting individual musicians for a band or groups for a solo artist.
- Linking artist external web resources and social media links directly to an artist portfolio.
- Enriching discography catalogs by pulling artist portraits and image galleries.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution results and provider response metadata for the request. |
| `alexandria[].alexandriaId` | A unique internal tracking hash identifier for the query execution. |
| `alexandria[].capability` | The specific operation executed by the underlying provider, such as 'releases/artist'. |
| `alexandria[].error.code` | A machine-readable error string indicating the reason for failure, such as 'upstream_blocked'. |
| `alexandria[].error.message` | A descriptive text explanation of why the upstream request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the upstream error, such as 403. |
| `alexandria[].provider` | The identifier of the data source provider that handled the request, such as 'discogs-com'. |
| `alexandria[].providerRequestId` | The unique request identifier assigned by the provider for the execution. |

### Notes

- The `artist_id` parameter accepts a string representing the numerical Discogs artist ID, which can be extracted from search results or `discogs.com/artist/<id>` URLs.
- You can find an artist's ID using [discogs/search](/apis/discogs/search) or list all their releases using [discogs/artist-releases](/apis/discogs/artist-releases).
- Data comes from Discogs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/artist.json`](../../../catalog/models/discogs/artist.json) · Store page: https://www.sandbase.ai/model/discogs/artist
