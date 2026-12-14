# ScrapeCreators Bluesky User Posts API: pricing, parameters and code examples

`scrapecreators/bluesky-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a paginated feed of posts from a Bluesky user, returning each post's uri, record text, author info, embed content, replyCount, repostCount, likeCount, quoteCount, and indexedAt.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/bluesky-user-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/bluesky-user-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/bluesky-user-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/bluesky-user-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/bluesky-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string |  | Bluesky handle.  |
| `user_id` | string |  | Bluesky 'did'. (For some reason Bluesky calls their user ids, 'did' for whatever reason).  |

## Details

This endpoint returns the most recent feed of posts from a specified Bluesky user. Requests require either the account's Bluesky handle or its decentralized identifier (DID). The response delivers post records alongside author metadata, engagement metrics, and embed structures.

### Use cases

- Tracking recent social updates and announcements published by a brand or organization handle.
- Measuring engagement performance across recent posts by aggregating like, repost, reply, and quote counts.
- Archiving post text, language metadata, and published timestamps for specific user accounts.
- Extracting embedded image links and external web cards shared in a user's feed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/bluesky-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "bsky.app"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | No | Bluesky handle. |
| `user_id` | string | No | Bluesky 'did'. (For some reason Bluesky calls their user ids, 'did' for whatever reason). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "2026-11-10T19:30:12.8Z",
  "feed": [
    {
      "author": {
        "associated": {
          "activitySubscription": {
            "allowSubscriptions": "followers"
          },
          "chat": {
            "allowIncoming": "none"
          }
        },
        "avatar": "https://cdn.bsky.app/img/avatar/plain/did:plc:z72i7hdynmk6r22z27h6tvur/bafkreihwihm6kpd6zuwhhlro75p5qks5qtrcu55jp3gddbfjsieiv7wuka",
        "createdAt": "2023-04-12T04:53:57.057Z",
        "did": "did:plc:z72i7hdynmk6r22z27h6tvur",
        "displayName": "Bluesky",
        "handle": "bsky.app",
        "labels": [],
        "status": {
          "cid": "bafyreihkojqw7p22odgjcbzjh5sh4vrntow24sd4nvntpqnddrd5pqma44",
          "embed": {
            "$type": "app.bsky.embed.external#view",
            "external": {
              "description": "Elon Take The Wheel Livestream: Alex Gibney, Director of \"MUSK\"",
              "thumb": "https://cdn.bsky.app/img/feed_thumbnail/plain/did:plc:z72i7hdynmk6r22z27h6tvur/bafkreifbiu2m3dnnhmzq4dk6u4227p3xuq3zzqhhzvibhuojnz6unengny",
              "title": "e.w. niedermeyer is live on Streamplace",
              "uri": "https://stream.place/niedermeyer.online"
            }
          },
          "expiresAt": "2026-10-20T17:00:37.680Z",
          "isActive": false,
          "labels": [],
          "record": {
            "$type": "app.bsky.actor.status",
            "createdAt": "2026-10-20T16:00:37.680Z",
            "durationMinutes": 60,
            "embed": {
              "$type": "app.bsky.embed.external",
              "external": {
                "$type": "app.bsky.embed.external#external",
                "description": "Elon Take The Wheel Livestream: Alex Gibney, Director of \"MUSK\"",
                "thumb": "...",
                "title": "e.w. niedermeyer is live on Streamplace",
                "uri": "https://stream.place/niedermeyer.online"
              }
            },
            "status": "app.bsky.actor.status#live"
          },
          "status": "app.bsky.actor.status#live",
          "uri": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.actor.status/self"
        },
        "verification": {
          "trustedVerifierStatus": "valid",
          "verifications": [],
          "verifiedStatus": "none"
        }
      },
      "bookmarkCount": 300,
      "cid": "bafyreicnt42y6vo6pfpvyro234ac4o6ijug6adwwrh7awflgrqlt4zibxq",
      "indexedAt": "2024-10-17T07:06:51.491Z",
      "labels": [],
      "likeCount": 63897,
      "quoteCount": 731,
      "record": {
        "$type": "app.bsky.feed.post",
        "createdAt": "2024-10-17T07:06:51.491Z",
        "langs": [
          "en"
        ],
        "text": "👋  Bluesky is an open social network that gives creators independence from platforms, developers the freedom to build, and users a choice in their experience..."
      },
      "replyCount": 8797,
      "repostCount": 9586,
      "threadgate": {
        "cid": "bafyreiahvvhl554rdiddx5ek73qpbpldhb5wjbxaddudnnjs4qkutj6tqe",
        "lists": [],
        "record": {
          "$type": "app.bsky.feed.threadgate",
          "createdAt": "2026-10-18T03:32:10.106Z",
          "hiddenReplies": [
            "at://did:plc:ao2vyokzaegtw37bh72kjk62/app.bsky.feed.post/3my2i2k3uyk2t"
          ],
          "post": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"
        },
        "uri": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.threadgate/3l6oveex3ii2l"
      },
      "uri": "at://did:plc:z72i7hdynmk6r22z27h6tvur/app.bsky.feed.post/3l6oveex3ii2l"
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An ISO 8601 timestamp string representing the pagination marker for subsequent feed entries. |
| `feed[]` | The list of post objects associated with the user's timeline. |
| `feed[].uri` | The AT Protocol URI identifying the post record. |
| `feed[].cid` | The content identifier string hashing the specific revision of the post record. |
| `feed[].indexedAt` | An ISO 8601 timestamp indicating when the post was indexed by the network. |
| `feed[].likeCount` | The total number of likes received by the post. |
| `feed[].repostCount` | The total number of reposts the post has received. |
| `feed[].replyCount` | The total number of direct replies posted to this entry. |
| `feed[].record.text` | The primary text body of the post. |
| `feed[].author.did` | The persistent decentralized identifier (DID) string of the post author. |

### Notes

- Users can be queried using either their `handle` (for example, `bsky.app`) or their `user_id` (a `did:plc:...` string).
- Although a `cursor` value is returned in the response, this endpoint does not accept a cursor parameter in requests, restricting queries to the initial page of posts.
- To retrieve details for a single specific post instead of a user feed, use [scrapecreators/bluesky-post](/apis/scrapecreators/bluesky-post).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/bluesky-user-posts.json`](../../../catalog/models/scrapecreators/bluesky-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/bluesky-user-posts
