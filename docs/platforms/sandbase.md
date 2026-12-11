# SandBase API: 2 endpoints with pricing and code examples

Call 2 SandBase endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`sandbase/image-to-prompt`](../models/sandbase/image-to-prompt.md) | Turn a picture into a text-to-image prompt and a negative prompt, written for Midjourney, Stable Diffusion or plain natural language. | from $0.003 per run, depending on parameters |
| [`sandbase/video-to-prompt`](../models/sandbase/video-to-prompt.md) | Watch a clip and write a text-to-video prompt for Sora, Veo, Kling or any model, with a negative prompt and a shot list. | from $0.01 per run, depending on parameters |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/image-to-prompt"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
