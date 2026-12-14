# Influencers.club Creators Enrich Raw API: pricing, parameters and code examples

`influencers-club/creators-enrich-raw` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.016 per call · **Modes:** sync

Enrich by handle raw.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.016)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-enrich-raw", "handle": "nasa", "platform": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-enrich-raw', {'handle': 'nasa', 'platform': 'discord'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-enrich-raw", {
  "handle": "nasa",
  "platform": "discord"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-enrich-raw", sandbase.Params{
	"handle": "nasa",
	"platform": "discord",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-enrich-raw` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |

## Details

The Influencers.club Creators Enrich Raw API returns the complete, unparsed JSON payload from an upstream social platform for a specified account. It requires a platform name and an account handle in the request body. Because the output preserves upstream platform structures, fields and nesting vary directly based on the platform requested.

### Use cases

- Retrieve raw platform-specific metadata such as Discord guild status and vanity URLs for an account.
- Monitor active community metrics including live online counts and total member numbers.
- Access upstream verification levels, premium tiers, and server feature lists without abstracted transformations.
- Fetch high-resolution avatar and profile picture URLs mapped directly from the source network.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-enrich-raw" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "discord": {
      "code": "nasa",
      "expires_at": null,
      "flags": null,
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
      "inviter": {},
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
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/TEhKHgiNVjb6IBSdJwZf7W0-IZJUGvHTSFKqx0qbJYxEZp3w5N-50CbXLNpW-Or7_c8dcuczwOsv58TsZr89h8RqJj3A15hl1aVpNWbbb6ux...",
      "type": 0
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.discord.code` | The vanity invite code or platform handle used to identify the target entity. |
| `result.discord.guild.id` | The unique numerical identifier string for the Discord server or guild. |
| `result.discord.guild.verification_level` | The integer representing the verification security level set on the Discord server. |
| `result.discord.profile.member_count` | The total count of users registered in the community server. |
| `result.discord.profile.online_count` | The number of community members currently online at the time of the query. |
| `result.discord.profile.premium_subscription_count` | The count of active premium server boosts applied to the guild. |
| `result.discord.profile.features` | An array of string flags indicating special features enabled on the server, such as 'COMMUNITY'. |
| `result.discord.profile_picture_hd` | A fully qualified URL to the high-resolution profile picture or server avatar image. |

### Notes

- The response payload structure is platform-dependent; querying Discord outputs a nested `discord` object, whereas other platforms will output their respective schemas.
- Optional and unconfigured upstream attributes frequently return as null or empty objects (such as `inviter` or `banner_hash`).
- This endpoint executes a single upstream pull without performing automated follow-ups or normalized schema mapping; for structured normalized profiles, use [influencers-club/creators-enrich-profile](/apis/influencers-club/creators-enrich-profile) or [influencers-club/creators-enrich-full](/apis/influencers-club/creators-enrich-full).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.016 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-raw.json`](../../../catalog/models/influencers-club/creators-enrich-raw.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-raw
