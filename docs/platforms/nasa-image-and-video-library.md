# NASA Image and Video Library API: 2 endpoints with pricing and code examples

Call 2 NASA Image and Video Library endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`images-nasa/get-asset`](../models/images-nasa/get-asset.md) | Get direct mp3/m4a/wav (or jpg/mp4) URLs, duration and credits for a clip found with search_media, or for a pasted images.nasa.gov/details… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=images-nasa%2Fget-asset#inspect) |
| [`images-nasa/search-media`](../models/images-nasa/search-media.md) | Find license-clean NASA sound effects or media: "rocket launch audio", "mission control countdown", "Apollo 11 images", or an album's audio. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=images-nasa%2Fsearch-media#inspect) |

## Quick start

[Preview `images-nasa/get-asset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=images-nasa%2Fget-asset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "images-nasa/get-asset", "nasa_id": "Ep386_Moon_Material_Flammability"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
