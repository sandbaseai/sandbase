# Vimeo API: 4 endpoints with pricing and code examples

Call 4 Vimeo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vimeo/get-video`](../models/vimeo/get-video.md) | You have a Vimeo video id or URL and need its metadata and stats. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vimeo%2Fget-video#inspect) |
| [`vimeo/get-video-transcript`](../models/vimeo/get-video-transcript.md) | You need what is said in a Vimeo video: a transcript, captions or subtitles, optionally in a specific language. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vimeo%2Fget-video-transcript#inspect) |
| [`vimeo/list-user-videos`](../models/vimeo/list-user-videos.md) | You want a Vimeo member's or organisation's uploads, for example to find a talk and then fetch its transcript. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vimeo%2Flist-user-videos#inspect) |
| [`vimeo/list-video-text-tracks`](../models/vimeo/list-video-text-tracks.md) | You want to know which languages a Vimeo video is captioned in, or whether its captions are human-made or auto-generated, before fetching… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vimeo%2Flist-video-text-tracks#inspect) |

## Quick start

[Preview `vimeo/get-video` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vimeo%2Fget-video) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vimeo/get-video", "video_id": "76979871"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
