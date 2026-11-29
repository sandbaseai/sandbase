# Mureka models API: 4 endpoints with pricing and code examples

Call 4 Mureka models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`mureka/8/instrumental`](../models/mureka/8/instrumental.md) | Mureka 8 Instrumental generates instrumental music without vocals from a text description or from an uploaded instrumental reference. | from $0.07 per run, depending on parameters |
| [`mureka/8/song`](../models/mureka/8/song.md) | Mureka 8 Song generates a complete song with vocals from your lyrics or from a text description, with genre, vocal gender, reference… | from $0.3 per run, depending on parameters |
| [`mureka/8/song/extend`](../models/mureka/8/song/extend.md) | Mureka 8 Song Extend lengthens a Mureka song or uploaded audio from a chosen timestamp with new lyrics, adding to the end or the beginning. | from $0.15 per run, depending on parameters |
| [`mureka/8/song/remix`](../models/mureka/8/song/remix.md) | Mureka 8 Song Remix re-arranges a Mureka song or uploaded full song into a new style using complete lyrics and a prompt for genre, mood,… | from $0.2 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/8/instrumental"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
