# Test a SandBase DeepSeek free chat request

Use [check_free_chat.py](../../examples/python/check_free_chat.py) to distinguish an HTTP 402 response from a busy upstream service or an incomplete stream. Python 3.9+ is sufficient. Run from the repository root.

## Preview without sending data

```sh
python3 examples/python/check_free_chat.py
```

Check the current price for the **exact** ID on the [default model page](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free) or [1214 model page](https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-1214-free) before sending. The [catalog snapshot](../models/deepseek/deepseek-v4.1-flash~3Afree.md) may lag the live service. The example only accepts two explicit IDs ending in `:free`. It never removes the suffix, retries, or falls back to a paid model.

## Send one request

Set `SANDBASE_API_KEY` privately in your environment. The command sends a fixed arithmetic question to the chat completions endpoint. A live request can consume quota.

```sh
python3 examples/python/check_free_chat.py --send
```

For a separate streaming test, add `--stream`. To test the other listed model, add `--model deepseek/deepseek-v4.1-flash-1214:free`. Each invocation with `--send` makes one request.

| Result | What to do |
|---|---|
| 200 and `verified` | The reply was 42. For streaming, the script also received the completion marker. This verifies only that request and workspace. |
| 200 with another result | Check for a truncated stream, an embedded error or an unexpected reply. |
| 401 | Check which workspace issued the key and whether it is active. |
| 402 | Confirm the exact ID, current terms and workspace eligibility. If the free ID still returns 402, keep the diagnostic details for support. |
| 429 | Wait for the rate limit to reset. |
| 503 | The service was unavailable. Try later. This response cannot establish whether the zero-balance check passed. |
| `network_error` | Check connectivity. A timeout alone cannot tell you whether the service received the request. |

The output includes UTC time, model ID, streaming flag, HTTP status when available and a result label. A request ID is included only when the response supplies a recognized format. Share the minimum needed with support. Keep keys, account identifiers, full headers and raw responses private.
