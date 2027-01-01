# Twitch API: 9 endpoints with pricing and code examples

Call 9 Twitch endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`twitch/get-clip`](../models/twitch/get-clip.md) | When you have a clip slug from list_channel_clips or a pasted twitch.tv/<login>/clip/<slug> or clips.twitch.tv/<slug> URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twitch%2Fget-clip#inspect) |
| [`twitch/get-video`](../models/twitch/get-video.md) | When you have a video id or a twitch.tv/videos/<id> URL and need its metadata and timeline before fetching playback. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twitch%2Fget-video#inspect) |
| [`twitch/get-video-chat`](../models/twitch/get-video-chat.md) | To read what chat said at a moment of an archived broadcast, or to walk the whole replay offset by offset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twitch%2Fget-video-chat#inspect) |
| [`twitch/list-channel-clips`](../models/twitch/list-channel-clips.md) | To find notable moments of a channel; chain slug into get_clip for playable MP4 URLs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twitch%2Flist-channel-clips#inspect) |
| [`twitch/list-channel-videos`](../models/twitch/list-channel-videos.md) | Start here for "what did this channel stream and when": pass a login (or a twitch.tv/<login>/videos URL) and chain the returned ids into… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=twitch%2Flist-channel-videos#inspect) |
| [`twitch/live-streams`](../models/twitch/live-streams.md) | Get currently live streams, optionally filtered by game/category. Returns streams sorted by relevance or viewer count with broadcaster… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=twitch%2Flive-streams#inspect) |
| [`twitch/search-streamers`](../models/twitch/search-streamers.md) | Search for Twitch channels/streamers by query. Returns matching channels with live status, follower counts, and current stream info.… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=twitch%2Fsearch-streamers#inspect) |
| [`twitch/streamer-profile`](../models/twitch/streamer-profile.md) | Get detailed profile information for a Twitch streamer including followers, description, partner status, social links, and current live… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=twitch%2Fstreamer-profile#inspect) |
| [`twitch/top-games`](../models/twitch/top-games.md) | List the top games and stream categories currently active on Twitch ranked by live viewership. Accepts an optional result limit and a page… | [$0.002084–$0.04168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=twitch%2Ftop-games#inspect) |

## Quick start

[Preview `twitch/get-clip` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=twitch%2Fget-clip) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitch/get-clip", "slug": "FrigidJollyStaplePJSalt-ixRiIMFH5WfmP8wz"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
