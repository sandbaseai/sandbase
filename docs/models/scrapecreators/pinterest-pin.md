# ScrapeCreators Pinterest Pin API: pricing, parameters and code examples

`scrapecreators/pinterest-pin` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches detailed information about a single Pinterest pin by URL, returning title, description, link, dominantColor, originPinner, pinner, images at multiple resolutions (imageSpec_236x through imageSpec_orig), and…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/pinterest-pin", "url": "https://www.pinterest.com/pin/837388124445330894/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/pinterest-pin', {'url': 'https://www.pinterest.com/pin/837388124445330894/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/pinterest-pin", {
  "url": "https://www.pinterest.com/pin/837388124445330894/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/pinterest-pin", sandbase.Params{
	"url": "https://www.pinterest.com/pin/837388124445330894/",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/pinterest-pin` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Pinterest pin URL.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `cache_max_age` | string |  | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the…  |

## Details

This API retrieves metadata and media assets for a single Pinterest pin given its URL. It returns structured details including post titles, descriptions, linked external domains, board assignments, creator profiles, engagement metrics, and image URLs across multiple resolutions. Optional parameters allow returning a trimmed payload or configuring a maximum cache age.

### Use cases

- Extract high-resolution image assets and visual dimensions from a Pinterest pin.
- Monitor engagement metrics such as total save counts and comment counts for a specific pin.
- Resolve destination links and merchant attribution data associated with shared Pinterest content.
- Retrieve the parent board metadata and creator profile information behind a shared post.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/pinterest-pin" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pin/837388124445330894/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Pinterest pin URL. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |
| `cache_max_age` | string | No | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the Caching page for details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "__typename": "Pin",
  "adData": null,
  "adMatchReason": 0,
  "adTargetingAttribution": null,
  "adTargetingAttributionReasons": null,
  "advertiserId": null,
  "affiliateDisclosure": null,
  "affiliateLink": null,
  "aggregatedPinData": {
    "aggregatedStats": {
      "saves": 16668
    },
    "commentCount": 3,
    "didItData": {
      "imagesCount": 7
    },
    "entityId": "4864424013985755715",
    "id": "QWdncmVnYXRlZFBpbkRhdGE6NDg2NDQyNDAxMzk4NTc1NTcxNQ==",
    "isShopTheLook": false
  },
  "attribution": null,
  "board": {
    "boardOrderModifiedAt": "Fri, 22 Jan 2021 18:18:01 +0000",
    "collaboratedByMe": false,
    "collaboratorPermissions": null,
    "coverImageSpec_216x146": {
      "url": "https://i.pinimg.com/216x146/08/f3/ce/08f3ce8979744ee1e40fae46795bdcd2.jpg"
    },
    "coverImageSpec_236x": {
      "url": "https://i.pinimg.com/236x/08/f3/ce/08f3ce8979744ee1e40fae46795bdcd2.jpg"
    },
    "coverImageSpec_400x300": {
      "url": "https://i.pinimg.com/400x300/08/f3/ce/08f3ce8979744ee1e40fae46795bdcd2.jpg"
    },
    "entityId": "837388193153492754",
    "followedByMe": false,
    "id": "Qm9hcmQ6ODM3Mzg4MTkzMTUzNDkyNzU0",
    "imageCoverHdUrl": "https://i.pinimg.com/474x/08/f3/ce/08f3ce8979744ee1e40fae46795bdcd2.jpg",
    "imageCoverUrl": "https://i.pinimg.com/200x150/08/f3/ce/08f3ce8979744ee1e40fae46795bdcd2.jpg",
    "imageThumbnailUrl": "https://i.pinimg.com/upload/837388193153492754_board_thumbnail_2021-01-22-18-10-07_16736_60.jpg",
    "isCollaborative": false,
    "layout": "default",
    "name": "backen",
    "owner": {
      "entityId": "837388261872757815",
      "id": "VXNlcjo4MzczODgyNjE4NzI3NTc4MTU="
    },
    "pinCount": 12,
    "privacy": "public",
    "sectionCount": 0,
    "url": "/ankem6571/backen/"
  },
  "boostAdsData": null,
  "campaignId": null,
  "canDeleteDidItAndComments": false,
  "carouselData": null,
  "category": "",
  "closeupAttribution": {
    "entityId": "190980977856614117",
    "firstName": "Chefkoch",
    "fullName": "Chefkoch",
    "id": "VXNlcjoxOTA5ODA5Nzc4NTY2MTQxMTc=",
    "username": "chefkochde"
  },
  "closeupUnifiedAttribution": {
    "__typename": "User",
    "adsOnlyProfileSite": null,
    "entityId": "190980977856614117",
    "followedByMe": false,
    "followerCount": 1392623,
    "fullName": "Chefkoch",
    "id": "VXNlcjoxOTA5ODA5Nzc4NTY2MTQxMTc=",
    "imageMediumUrl": "https://i.pinimg.com/75x75_RS/63/40/27/6340275dd28b4eec333a5ee1c55bf7e0.jpg",
    "isAdsOnlyProfile": false,
    "isVerifiedMerchant": false,
    "username": "chefkochde",
    "verifiedIdentity": {
      "verified": true
    }
  },
  "closeupUnifiedDescription": "Selbstgebackenes Knoblauchbrot - für 1 Brot, aus einer Springform. Über 1103 Bewertungen und für sehr gut befunden. Mit ► Portionsrechner ► Kochbuch ► Video-...",
  "closeupUnifiedTitle": "Selbstgebackenes Knoblauchbrot von Chefkoch-Video",
  "collectionPin": null,
  "commentsDisabled": false,
  "createdAt": "Sat, 20 Apr 2019 15:54:54 +0000",
  "creativeOverlayImages": null,
  "creatorClass": null,
  "description": "Selbstgebackenes Knoblauchbrot 5",
  "descriptionHtml": "Selbstgebackenes Knoblauchbrot 5",
  "descriptionLinks": [],
  "digitalMediaSourceType": null,
  "domain": "chefkoch.de",
  "dominantColor": "#7c6e42",
  "doneByMe": false,
  "embed": null,
  "entityId": "837388124445330894",
  "genAiTopics": null,
  "gridAttribution": {
    "entityId": "190980977856614117",
    "fullName": "Chefkoch",
    "id": "VXNlcjoxOTA5ODA5Nzc4NTY2MTQxMTc=",
    "imageMediumUrl": "https://i.pinimg.com/75x75_RS/63/40/27/6340275dd28b4eec333a5ee1c55bf7e0.jpg",
    "imageSmallUrl": "https://i.pinimg.com/30x30_RS/63/40/27/6340275dd28b4eec333a5ee1c55bf7e0.jpg",
    "isVerifiedMerchant": false,
    "username": "chefkochde",
    "verifiedIdentity": {
      "verified": true
    }
  },
  "gridDescription": "Selbstgebackenes Knoblauchbrot 5",
  "gridTitle": "Selbstgebackenes Knoblauchbrot von Chefkoch-Video",
  "hasActiveBoostAds": false,
  "hasBeenBoostPromoted": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `entityId` | The unique numerical identifier of the pin as a string. |
| `createdAt` | The creation timestamp of the pin formatted as an RFC 2822 date string. |
| `closeupUnifiedTitle` | The primary title of the pin displayed in closeup views. |
| `closeupUnifiedDescription` | The full text description associated with the pin. |
| `dominantColor` | The dominant hex color code representing the pin's primary image. |
| `link` | The external target URL that the pin points to. |
| `aggregatedPinData.aggregatedStats.saves` | The total count of user saves recorded for this pin. |
| `board.name` | The display name of the Pinterest board where the pin is organized. |
| `images_orig.url` | The direct URL to the full-resolution original image file. |
| `pinJoin.annotationsWithLinksArray[].name` | The text label of an auto-generated visual topic annotation linked to related ideas. |

### Notes

- The input requires a full Pinterest pin URL provided in the `url` parameter.
- Set the optional `trim` parameter to `true` to remove extended metadata and return an abbreviated payload.
- Use the `cache_max_age` parameter (such as `1d`) to serve cached responses when available instead of initiating a live scrape.
- To look up pins via query keywords or explore boards, use [scrapecreators/pinterest-search-pins](/apis/scrapecreators/pinterest-search-pins) or [scrapecreators/pinterest-board](/apis/scrapecreators/pinterest-board).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/pinterest-pin.json`](../../../catalog/models/scrapecreators/pinterest-pin.json) · Store page: https://www.sandbase.ai/model/scrapecreators/pinterest-pin
