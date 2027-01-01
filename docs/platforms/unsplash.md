# Unsplash API: 7 endpoints with pricing and code examples

Call 7 Unsplash endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`unsplash/get-collection`](../models/unsplash/get-collection.md) | Reading a pasted https://unsplash.com/collections/{id}/{slug} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=unsplash%2Fget-collection#inspect) |
| [`unsplash/get-photo`](../models/unsplash/get-photo.md) | Reading a pasted https://unsplash.com/photos/{slug} URL, or details for a photo id from search_photos. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=unsplash%2Fget-photo#inspect) |
| [`unsplash/get-topic`](../models/unsplash/get-topic.md) | Reading a pasted https://unsplash.com/t/{slug} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=unsplash%2Fget-topic#inspect) |
| [`unsplash/get-user`](../models/unsplash/get-user.md) | Creator details for attribution or to check whether a photographer is for hire. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=unsplash%2Fget-user#inspect) |
| [`unsplash/list-topics`](../models/unsplash/list-topics.md) | Discovering topic slugs for get_topic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=unsplash%2Flist-topics#inspect) |
| [`unsplash/related-photos`](../models/unsplash/related-photos.md) | More photos like a given one (id, slug or https://unsplash.com/photos/{slug} URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=unsplash%2Frelated-photos#inspect) |
| [`unsplash/search-photos`](../models/unsplash/search-photos.md) | Search Unsplash for free stock photos by keyword. Returns image URLs in several sizes, dimensions, alt text, the photographer's name and… | [variable (reference: $0.0033)](https://sandbaseai.github.io/cli/?model=unsplash%2Fsearch-photos#inspect) |

## Quick start

[Preview `unsplash/get-collection` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=unsplash%2Fget-collection) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "unsplash/get-collection", "collection": "9014323"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
