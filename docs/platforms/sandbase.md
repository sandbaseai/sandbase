# SandBase models and data APIs on SandBase · Pricing and examples

4 models · 2 data APIs

Choose a category, then open an ID for pricing, inputs and code examples.

- [Audio models (1)](#audio-models)
- [Data APIs (2)](#data-apis)
- [Image models (3)](#image-models)
- [Quick start](#quick-start)

## Audio models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase/audio-to-midi`](../models/sandbase/audio-to-midi.md) | Transcribe a recording into a MIDI file. Select instruments, adjust timing quantization, preserve velocity and optionally return note data… | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=sandbase%2Faudio-to-midi#inspect) |

## Data APIs

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase/image-to-prompt`](../models/sandbase/image-to-prompt.md) | Turn a picture into a text-to-image prompt and a negative prompt, written for Midjourney, Stable Diffusion or plain natural language. | [$0.003 per run](https://sandbaseai.github.io/cli/?model=sandbase%2Fimage-to-prompt#inspect) |
| [`sandbase/video-to-prompt`](../models/sandbase/video-to-prompt.md) | Watch a clip and write a text-to-video prompt for Sora, Veo, Kling or any model, with a negative prompt and a shot list. | [$0.01 per run](https://sandbaseai.github.io/cli/?model=sandbase%2Fvideo-to-prompt#inspect) |

## Image models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sandbase/upscale-image-air`](../models/sandbase/upscale-image-air.md) | Fast, deterministic photo restoration and super-resolution up to 4K powered by 4xNomosWebPhoto_RealPLKSR. Ideal for high-throughput,… | [$0.002 per run](https://sandbaseai.github.io/cli/?model=sandbase%2Fupscale-image-air#inspect) |
| [`sandbase/upscale-image-air:free`](../models/sandbase/upscale-image-air~3Afree.md) | Free rate-limited tier of Image Upscale Air powered by 4xNomosWebPhoto_RealPLKSR. Fast, deterministic photo restoration and… | [free](https://sandbaseai.github.io/cli/?model=sandbase%2Fupscale-image-air%3Afree#inspect) |
| [`sandbase/upscale-image-pro`](../models/sandbase/upscale-image-pro.md) | Restore and upscale images up to 4K with SeedVR2-3B one-step diffusion super-resolution. Preserves fine texture and alpha transparency… | [$0.008 per run](https://sandbaseai.github.io/cli/?model=sandbase%2Fupscale-image-pro#inspect) |

## Quick start

[Preview `sandbase/audio-to-midi` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sandbase%2Faudio-to-midi) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase/audio-to-midi", "include_notes": true, "input_url": "https://static.sandbase.ai/examples/1f88ee09-38d2-470a-a90c-2e3c16132e95/input/e8723fdf-d507-4398-a66c-5b5fc7091f5c.wav", "transcription_mode": "solo_piano"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
