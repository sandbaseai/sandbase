# Influencers.club Creators Enrich Full API: pricing, parameters and code examples

`influencers-club/creators-enrich-full` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.5 per call · **Modes:** sync

Enrich by handle full.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.5)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-enrich-full", "handle": "nasa", "platform": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-enrich-full', {'handle': 'nasa', 'platform': 'discord'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-enrich-full", {
  "handle": "nasa",
  "platform": "discord"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-enrich-full", sandbase.Params{
	"handle": "nasa",
	"platform": "discord",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-enrich-full` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |
| `email_required` | string |  | email required  |
| `include_lookalikes` | boolean |  | include lookalikes  |
| `include_audience_data` | boolean |  | include audience data  |

## Details

This API retrieves comprehensive profile and community metadata for a creator or server account across supported social networks. It requires a creator handle and platform name, with optional parameters to filter by email presence or request lookalikes and audience data.

### Use cases

- Retrieving active membership numbers and server tier metrics for a Discord community handle.
- Checking for verified creator email contact availability prior to outreach.
- Fetching high-resolution profile imagery and branding assets for internal creator dashboards.
- Auditing enabled community features and verification levels for social accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-enrich-full" \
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
| `include_lookalikes` | boolean | No | include lookalikes |
| `include_audience_data` | boolean | No | include audience data |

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
      "profile_picture": "https://pictures.influencersclub.workers.dev/img/y1HLpGJu_ol8n2jf6gd9KX3P0C7N1waKc6PRTKoi2jjocAEUfjq4MkBZ5lGIn_Lbzhf7LnLDvti0k8d3X_O1bgkhJQvo4QuqVfA2VzGDJzsq...",
      "profile_picture_hd": "https://pictures.influencersclub.workers.dev/img/YEJ7W5smzYhIQk9ql-LI_U1LYQc_p1H7dM91yuK2ZlAyCEYb7SplhkWPwPt34-pxIMtlX4CDyR4Sm5-AvAstTiCKgoQrd9or-o-LWbfeUgQL...",
      "type": 0
    },
    "email": null,
    "email_status": "no_email",
    "email_type": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.discord.code` | The vanity code or handle string associated with the Discord server. |
| `result.discord.guild.id` | The unique numerical identifier for the Discord guild. |
| `result.discord.guild.premium_subscription_count` | The total number of active server boosts applied to the guild. |
| `result.discord.profile.member_count` | The total number of members in the community. |
| `result.discord.profile.online_count` | The number of members currently online at the time of data collection. |
| `result.discord.profile.features[]` | String flags indicating enabled server capabilities, such as "COMMUNITY". |
| `result.discord.profile_picture_hd` | URL to the high-definition profile picture or server avatar image. |
| `result.email` | The retrieved contact email address for the creator, or null if unavailable. |
| `result.email_status` | A string describing the presence or status of the creator's email, such as "no_email". |

### Notes

- Requests require both handle and platform in the JSON body, with optional booleans for lookalikes and audience data.
- Fields such as email, description, and splash return null when no data is present for the requested account.
- This endpoint returns a single full upstream profile without automatic follow-up fetches; for lightweight lookups, use [influencers-club/creators-enrich-profile](/apis/influencers-club/creators-enrich-profile).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.5 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-full.json`](../../../catalog/models/influencers-club/creators-enrich-full.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-full
