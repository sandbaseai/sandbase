# DuckDuckGo AI Chat Answer API: pricing, parameters and code examples

`duckduckgo/ai-chat` · data API · DuckDuckGo · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get the answer DuckDuckGo's Duck.ai chat gives for a question with a chosen chat model, with answer text and a token for follow-up questions.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "duckduckgo/ai-chat", "q": "How does a heat pump work?"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('duckduckgo/ai-chat', {'q': 'How does a heat pump work?'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("duckduckgo/ai-chat", {
  "q": "How does a heat pump work?"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "duckduckgo/ai-chat", sandbase.Params{
	"q": "How does a heat pump work?",
})
```

Same call via the path form: `POST /v1/api/duckduckgo/ai-chat` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the prompt you want to send to Duck AI, DuckDuckGo's AI chat.  |
| `chat_model` | string |  | AI model for the answer. Use gpt-5.6-luna, verified on SandBase. Claude Haiku 4.5 is currently unavailable in our tests (HTTP 503). See the model guide for other upstream-listed choices and their validation status.  |
| `json_restrictor` | string |  | Parameter defines the fields you want to include in the output, reducing payload size for faster response. See the JSON Restrictor documentation for more details.  |
| `subsequent_request_token` | string |  | Parameter defines the token used to continue a Duck AI conversation. Pass this token with a new `q` to send a follow-up prompt that includes the previous prompts and answers as context (multi-turn). The token is…  |

## Details

Get an answer from DuckDuckGo's Duck.ai chat, with answer text and a continuation token for follow-up questions. Use `gpt-5.6-luna`, which has been verified on SandBase.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "duckduckgo/ai-chat", "q": "How does a heat pump work?", "chat_model": "gpt-5.6-luna"}'
```

The answer and continuation token are returned in `outputs[0].data` as structured JSON.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Question or follow-up prompt to send to Duck.ai. |
| `chat_model` | string | No | AI model used for the answer. The upstream default is `gpt-5.6-luna`; see the choices and validation status below. |
| `subsequent_request_token` | string | No | Continuation token returned by the previous response. Send it with a new `q` to retain the conversation context. |
| `json_restrictor` | string | No | Select response fields to reduce the returned JSON payload. |

### Chat model choices

These values are listed by the upstream service. Validation status below is from December 4, 2026.

| `chat_model` | Model | Validation status |
|---|---|---|
| `gpt-5.6-luna` | GPT-5.6 Luna | Verified; recommended. This is also the upstream default. |
| `gpt-6-luna` | GPT-6 Luna | Not tested in this review. |
| `gpt-5.4-mini` | GPT-5.4 mini | Not tested in this review. |
| `claude-haiku-4-5` | Claude Haiku 4.5 | Currently unavailable. Both verification runs failed; upstream attempts returned HTTP 503. |
| `mistral-small-2603` | Mistral Small 4 | Not tested in this review. |
| `tinfoil/gpt-oss-120b` | gpt-oss 120B | Not tested in this review. |
| `tinfoil/gemma4-31b` | Gemma 4 31B | Not tested in this review. |

### Follow-up questions

Pass the continuation token from the latest response as `subsequent_request_token` together with the next question in `q`. The token carries the conversation history and grows with each turn. Conversations longer than about 16,000 characters across prompts and answers cannot be continued because the resulting request is too long.

### Pricing

$0.010 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/duckduckgo/ai-chat.json`](../../../catalog/models/duckduckgo/ai-chat.json) · Store page: https://www.sandbase.ai/model/duckduckgo/ai-chat
