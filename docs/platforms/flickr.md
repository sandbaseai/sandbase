# Flickr API: 10 endpoints with pricing and code examples

Call 10 Flickr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`flickr/contact-photos`](../models/flickr/contact-photos.md) | Get recent photos uploaded by accounts that a target Flickr user follows using their NSID. Results return image URLs, titles, author… | [$0.013416 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Fcontact-photos#inspect) |
| [`flickr/group-discussions`](../models/flickr/group-discussions.md) | List recent discussion posts from a specified Flickr group using its group NSID. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Fgroup-discussions#inspect) |
| [`flickr/group-photos`](../models/flickr/group-photos.md) | Get the newest photos added to a Flickr group pool using the group's NSID. | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Fgroup-photos#inspect) |
| [`flickr/multi-user-posts`](../models/flickr/multi-user-posts.md) | List recent photos from up to ten Flickr photographers in a single query. Filter results across the specified user IDs by an optional tag. | [$0.013416 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Fmulti-user-posts#inspect) |
| [`flickr/photo-detail`](../models/flickr/photo-detail.md) | Get metadata, dimensions, direct image links, and license information for a single Flickr photo using its web URL or short link. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Fphoto-detail#inspect) |
| [`flickr/related-tags`](../models/flickr/related-tags.md) | List the most frequent co-occurring tags for a given Flickr tag based on the newest public photo uploads. Returns occurrence counts,… | [$0.013416 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Frelated-tags#inspect) |
| [`flickr/search`](../models/flickr/search.md) | Search Flickr photos and videos matching a query keyword. Returns media URLs, titles, author details, and timestamp metadata. | [$0.036–$0.18 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=flickr%2Fsearch#inspect) |
| [`flickr/tag`](../models/flickr/tag.md) | Retrieve the latest public photos matching one or more tags on Flickr. Accepts up to ten comma-separated tags and an optional match mode. | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Ftag#inspect) |
| [`flickr/user-favorites`](../models/flickr/user-favorites.md) | List up to 20 of the most recently favorited photos for a specified Flickr user account. | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=flickr%2Fuser-favorites#inspect) |
| [`flickr/user-posts`](../models/flickr/user-posts.md) | List uploaded photos and videos for a target Flickr account using its internal NSID. | [$0.036–$0.18 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=flickr%2Fuser-posts#inspect) |

## Quick start

[Preview `flickr/contact-photos` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=flickr%2Fcontact-photos) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/contact-photos", "user_id": "66325452@N02"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
