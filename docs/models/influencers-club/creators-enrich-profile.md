# Influencers.club Creators Enrich Profile API: pricing, parameters and code examples

`influencers-club/creators-enrich-profile` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.1 per call · **Modes:** sync

Enrich by handle profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.1)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-enrich-profile", "handle": "nasa", "platform": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-enrich-profile', {'handle': 'nasa', 'platform': 'discord'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-enrich-profile", {
  "handle": "nasa",
  "platform": "discord"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-enrich-profile", sandbase.Params{
	"handle": "nasa",
	"platform": "discord",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-enrich-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |
| `email_required` | string |  | email required  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Enrich by handle profile. One upstream call, 50 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/enrich-by-handle-profile/public_v1_creators_enrich_handle_profile_create

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-enrich-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa", "platform": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Handle. |
| `platform` | string | Yes | Platform. |
| `email_required` | string | No | email required |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "discord": {
      "code": "nasa",
      "expires_at": null,
      "guild": {
        "banner": null,
        "description": null,
        "icon": "a_49455399f71eaed18307ea1b9961acf9",
        "id": "1527414693218619434",
        "name": "# 𝗨𝗞",
        "nsfw": false,
        "nsfw_level": 0,
        "premium_subscription_count": 14,
        "premium_tier": 3,
        "splash": null,
        "vanity_url_code": "nasa",
        "verification_level": 1
      },
      "id": "1527811468764909568",
      "profile": {
        "badge": 5,
        "badge_color_primary": null,
        "badge_color_secondary": null,
        "badge_hash": "518d5b14c12e9f247bf5135da76a729f",
        "banner_hash": null,
        "custom_banner_hash": null,
        "description": null,
        "features": [
          "COMMUNITY"
        ],
        "game_activity": {},
        "game_application_ids": [],
        "icon_hash": "a_49455399f71eaed18307ea1b9961acf9",
        "id": "1527414693218619434",
        "member_count": 869,
        "name": "# 𝗨𝗞",
        "online_count": 127,
        "premium_subscription_count": 14,
        "premium_tier": 3,
        "tag": "１０１",
        "traits": [],
        "visibility": 1
      },
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/15G8S-GOtDf3au7HC-z7qLAEgkvyZCPGTEbGwRkdaDFQcePUvt0qxtudhK_pMJFN_kG29LbbGctGprgVWa5zbNa2Y4w9yY8aWjcxMa5uWZtX...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/QYISUogSJOzaBhaNmPeoelMAjqW8JmX5JVePSAzJhD0uKixKpA3oyqs0rrmAD7Lr2m5Yc39bntg4yqQUR260NopnbfIbkBvZ_CINaSuf7mEo...",
      "type": 0
    },
    "email": null,
    "email_status": "no_email",
    "email_type": null
  }
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.1 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-profile.json`](../../../catalog/models/influencers-club/creators-enrich-profile.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-profile
