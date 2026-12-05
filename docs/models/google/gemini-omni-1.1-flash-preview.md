# Google: Gemini Omni 1.1 Flash Preview API: pricing, parameters and code examples

`google/gemini-omni-1.1-flash-preview` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $1.5 input / $9 output per 1M tokens · **Modes:** sync

Gemini Omni 1.1 Flash Preview is Google's natively multimodal Omni model, served through the Gemini Interactions API (/v1beta/interactions). It accepts text, image, audio and video input and returns multimodal output, including video generation and editing.

## Pricing

- Input **$1.5** / output **$9** per 1M tokens (USD)
- reasoning: 9

## Call it

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-omni-1.1-flash-preview", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python**

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-omni-1.1-flash-preview', messages=[{"role": "user", "content": "Hello"}])
```

**TypeScript**

```ts
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-omni-1.1-flash-preview", messages: [{ role: "user", content: "Hello" }] });
```

**Go** ([sdk/go](../../../sdk/go))

```go
resp, err := c.Chat(ctx, "google/gemini-omni-1.1-flash-preview", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
```


Capabilities: `chat`, `video_output`
## Details

Gemini Omni 1.1 Flash Preview is Google's natively multimodal Omni model. It takes text, images and video as input and returns video with synchronized audio, plus text. Google model ID: `gemini-omni-1.1-flash-preview`.

**Status:** Preview. Google has deprecated this model; new integrations should use `google/gemini-omni-1.2-flash`.

### Endpoint

This model is only available on the Gemini Interactions API. It does not accept `/v1/chat/completions` or `generateContent`.

```
POST https://api.sandbase.ai/v1beta/interactions
Authorization: Bearer $SANDBASE_API_KEY
Content-Type: application/json
```

Request and response bodies follow [Google's Interactions API](https://ai.google.dev/gemini-api/docs/omni), so the official Google SDK works when pointed at the SandBase base URL.

### Generate a video from text

```bash
curl -sS --max-time 600 https://api.sandbase.ai/v1beta/interactions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "google/gemini-omni-1.1-flash-preview",
    "input": "A red paper boat floating on a calm pond, gentle ripples.",
    "response_format": {
      "type": "video",
      "aspect_ratio": "16:9",
      "resolution": "720p",
      "duration": "8s"
    }
  }'
```

| `response_format` field | Values |
|---|---|
| `aspect_ratio` | `16:9`, `9:16` |
| `resolution` | `360p`, `720p` (default), `1080p`, `4k` |
| `duration` | 3–10 seconds (default 8), written as a string such as `"8s"` |

### Use images or a video as input

Put media parts before the text prompt in `input`. Send files as base64 without line breaks.

```json
{
  "model": "google/gemini-omni-1.1-flash-preview",
  "input": [
    {"type": "image", "data": "<base64>", "mime_type": "image/jpeg"},
    {"type": "text", "text": "Animate this scene with a slow camera push-in."}
  ]
}
```

For editing, send the source video as `{"type": "video", "data": "<base64>", "mime_type": "video/mp4"}`. Large videos produce large request bodies; build the JSON in a file and send it with `curl --data-binary @request.json` rather than as a command-line argument.

Supported tasks (per Google's model page): text to video, image to video, subject references, first and last frames, video editing and video extension. To force a task, set `"generation_config": {"video_config": {"task": "image_to_video"}}` (`text_to_video`, `image_to_video`, `reference_to_video`, `edit`).

### Response

The request waits for the result and returns an Interaction object. Always check `status`:

- `completed`: the video is in `steps[]`, in the step with `"type": "model_output"`, as `{"type": "video", "mime_type": "video/mp4", "data": "<base64>"}`. Decode `data` to get the MP4.
- `in_progress`: the generation is still running. Fetch it later with `GET /v1beta/interactions/{id}`, using the `id` from the response.

Example of decoding the result in Python:

```python
import base64, json
resp = json.load(open("response.json"))
for step in resp["steps"]:
    for part in step.get("content") or []:
        if part.get("type") == "video":
            open("output.mp4", "wb").write(base64.b64decode(part["data"]))
```

### Run in the background

To return immediately and poll, add `"background": true` and `"store": true`. The response has `"status": "in_progress"` and an `id`; poll until `status` is no longer `in_progress`:

```bash
curl -sS https://api.sandbase.ai/v1beta/interactions/$INTERACTION_ID \
  -H "Authorization: Bearer $SANDBASE_API_KEY"
```

### Billing

You pay per token, using the counts in the response `usage`:

| Token type | Price per 1M tokens |
|---|---|
| Input (text, image, video) | $1.50 |
| Text output | $9.00 |
| Thinking (`total_thought_tokens`) | $9.00 |
| Video output | $17.50 |

Google counts output video at a fixed number of tokens per second: 1,931 at 360p, 5,792 at 720p, 8,688 at 1080p, 17,376 at 4k. Approximate video cost:

| | 360p | 720p | 1080p | 4k |
|---|---|---|---|---|
| Per second | $0.034 | $0.101 | $0.152 | $0.304 |
| 8 seconds | $0.27 | $0.81 | $1.22 | $2.43 |

Thinking and input tokens are added on top. The model may return a video even when the prompt only asks for text, so budget for a video-length charge on every request. Failed requests are not charged.

### Also on SandBase

For single generations without multi-turn editing, the same model is available as task models on `/v1/run`, for example `google/gemini-omni-flash/1.1/text-to-video`.

---
Machine-readable: [`catalog/models/google/gemini-omni-1.1-flash-preview.json`](../../../catalog/models/google/gemini-omni-1.1-flash-preview.json) · Store page: https://www.sandbase.ai/model/google/gemini-omni-1.1-flash-preview
