# Claude.com Get Pricing API: pricing, parameters and code examples

`claude-com/get-pricing` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To answer what a Claude plan costs, what each plan includes, how Team seats are priced, or what a Claude model costs per token as claude.com shows it.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/get-pricing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/get-pricing', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-com/get-pricing", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-com/get-pricing", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-com/get-pricing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `segment` | string |  | Only this tab. Defaults to every tab.  |
| `include_comparison` | boolean |  | Include the feature comparison tables. Defaults to false.  |

## Details

Claude plans and prices from claude.com/pricing as structured data, per tab: Individual (Free, Pro, Max), Team and Enterprise (seat prices, annual and monthly), and API (current and legacy model prices per million tokens for input, output and prompt caching read and report, with long-prompt tiers, plus priced platform features such as Managed Agents, web search and code execution), with disclaimers and notes and the pricing FAQ. Set `include_comparison` for the full feature comparison tables, and `segment` for one tab. Prices are the US dollar prices the page server-renders.

### When to use

To answer what a Claude plan costs, what each plan includes, how Team seats are priced, or what a Claude model costs per token as claude.com shows it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/get-pricing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_comparison` | boolean | No | Include the feature comparison tables. Defaults to false. |
| `segment` | string | No | Only this tab. Defaults to every tab. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "currency": "USD",
  "faq": [
    {
      "answer": "The Pro plan gives you everything in a Free plan with more usage and more of Claude's capabilities. That includes Claude Code, along with projects to organiz...",
      "question": "What do I get with Claude Pro?"
    }
  ],
  "observed_at_ms": 1797167760299,
  "segment": null,
  "segments": [
    {
      "api_models": [],
      "comparison": null,
      "label": "Individual",
      "notes": [
        "*Usage limits apply. How fast you reach a limit depends on the model you use, how long your chats are, and how large your files are."
      ],
      "plans": [
        {
          "features": [
            "Limited usage every 5 hours and every week*"
          ],
          "features_title": null,
          "name": "Free",
          "price_note": "Free for everyone",
          "price_text": "$0",
          "price_usd": 0,
          "prices": [
            {
              "amount_usd": 0,
              "code": "free",
              "field": null,
              "text": "$0"
            }
          ],
          "seats": [],
          "subtitle": "Try Claude"
        }
      ],
      "platform_features": [],
      "segment": "individual"
    }
  ],
  "source_url": "https://claude.com/pricing",
  "unrendered_tabs": []
}
```

### Notes

- Data comes from Claude.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/get-pricing.json`](../../../catalog/models/claude-com/get-pricing.json) · Store page: https://www.sandbase.ai/model/claude-com/get-pricing
