# Influencers.club Dictionary Games API: pricing, parameters and code examples

`influencers-club/dictionary-games` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.001 per call · **Modes:** sync

Twitch Games.

## Pricing

- **$0.001 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-games"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-games', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-games", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-games", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-games` with the body above minus `model`.

## Details

This API retrieves a reference dictionary of Twitch game categories used for creator search and classification. It takes an empty JSON object with no required request parameters. Responses provide standardized game taxonomy records or upstream provider status metadata.

### Use cases

- Populate game category dropdown filters in influencer discovery platforms.
- Validate Twitch category identifiers before executing gaming creator searches.
- Map internal game catalogs against standard streaming platform classifications.
- Cache supported gaming tags to cross-reference with YouTube topics from [influencers-club/dictionary-yt-topics](/apis/influencers-club/dictionary-yt-topics).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-games" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3e43d3e934f1493dc809c1de40fed7e3be2ec4f28edf8be355c0793629463432",
      "capability": "dictionary/games",
      "error": {
        "code": "provider_error",
        "message": "We couldn’t complete this request. Please try again later.",
        "status": 502
      },
      "feedbackRef": "auKHh2papbv",
      "feedbackToken": "v1.WyIzZTQzZDNlOTM0ZjE0OTNkYzgwOWMxZGU0MGZlZDdlM2JlMmVjNGYyOGVkZjhiZTM1NWMwNzkzNjI5NDYzNDMyIiwiaW5mbHVlbmNlcnMtY2x1YiIsImRpY3Rpb25hcnkvZ2FtZXMiLDE3OTcxNTA1OT...",
      "provider": "influencers-club",
      "providerRequestId": "106ce429-fd13-48f9-93a9-b14bf49c2fce"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider response records and execution metadata. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the execution record. |
| `alexandria[].capability` | Identifier string for the executed dictionary endpoint capability. |
| `alexandria[].error.code` | Standard error code string returned by the provider if the request fails. |
| `alexandria[].error.message` | Text description of the error encountered during execution. |
| `alexandria[].error.status` | HTTP status code integer associated with the provider error. |
| `alexandria[].feedbackRef` | Short alphanumeric identifier used for logging and tracking support requests. |
| `alexandria[].provider` | Identifier string for the underlying data provider. |
| `alexandria[].providerRequestId` | UUID assigned to the specific query by the provider. |

### Notes

- The request payload requires an empty JSON object with no parameters.
- Pagination is explicit on successful lists, and optional fields may be omitted or null.
- To retrieve related classification taxonomies, see [influencers-club/dictionary-yt-topics](/apis/influencers-club/dictionary-yt-topics) and [influencers-club/dictionary-niche](/apis/influencers-club/dictionary-niche).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-games.json`](../../../catalog/models/influencers-club/dictionary-games.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-games
