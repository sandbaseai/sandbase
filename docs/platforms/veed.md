# VEED models API: 4 endpoints with pricing and code examples

Call 4 VEED models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`veed/clean-audio`](../models/veed/clean-audio.md) | VEED Clean Audio turns noisy speech recordings of up to 30 minutes into studio-quality 48 kHz voice with loudness normalization. It… | about $0.0125 per call |
| [`veed/fabric/2.0`](../models/veed/fabric/2.0.md) | VEED Fabric 2.0 turns one portrait, presenter or character image and an audio recording into a lip-synced talking video up to five minutes… | about $36 per call |
| [`veed/lipsync/2.0`](../models/veed/lipsync/2.0.md) | VEED Lipsync 2.0 makes the person in a video articulate a new audio track. | about $0.35 per call |
| [`veed/reframe`](../models/veed/reframe.md) | VEED Reframe turns a landscape, square or 4:5 talking video into a 9:16 vertical video that follows the active speaker by voice, with… | about $5 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "veed/clean-audio", "audio": "https://static.sandbase.ai/examples/da4e8ed5-e2e4-4fd7-974a-6a9f7a4b77ba/input/ddc7ed57-efbf-4f93-8da9-2a51e2973294.m4a"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
