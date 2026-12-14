# Influencers.club Instagram Connected Socials API: pricing, parameters and code examples

`influencers-club/instagram-connected-socials` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.25 per call · **Modes:** sync

Connected Socials.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.25)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/instagram-connected-socials", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/instagram-connected-socials', {'url': 'https://www.instagram.com/mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/instagram-connected-socials", {
  "url": "https://www.instagram.com/mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/instagram-connected-socials", sandbase.Params{
	"url": "https://www.instagram.com/mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/instagram-connected-socials` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported.  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Connected Socials. One upstream call, 125 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/connected-socials/public_v1_creators_socials_create Platform is fixed to Instagram; pass the canonical Instagram profile URL as url.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/instagram-connected-socials" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram profile URL, such as https://www.instagram.com/mrbeast/. Short links are unsupported. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": [
    {
      "engagement_percent": 1.7000000476837158,
      "follower_count": 5296142,
      "full_name": "Marques Brownlee",
      "gender": "male",
      "has_brand_deals": true,
      "has_link_in_bio": false,
      "is_business": false,
      "is_creator": true,
      "is_verified": true,
      "links_in_bio": [
        "http://youtube.com/MKBHD"
      ],
      "location": "New York City, New York, United States",
      "platform": "instagram",
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/vIA8uP3QRmoMV2w0ZM3OlG8A5iW-45EHFzVikiL0TYJUWYpL7n_BQ2Du_xa3q8Pvxj_TSajdIZZ7UyyfcUOV5P6kadGdnYNv0prSEXFqhV7S...",
      "speaking_language": "en",
      "url": "https://www.instagram.com/mkbhd",
      "user_id": "28943446",
      "username": "mkbhd"
    }
  ]
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.25 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/instagram-connected-socials.json`](../../../catalog/models/influencers-club/instagram-connected-socials.json) · Store page: https://www.sandbase.ai/model/influencers-club/instagram-connected-socials
