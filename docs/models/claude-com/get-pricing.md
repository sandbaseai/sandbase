# Claude.com Get Pricing API: pricing, parameters and code examples

`claude-com/get-pricing` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To answer what a Claude plan costs, what each plan includes, how Team seats are priced, or what a Claude model costs per token as claude.com shows it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves current pricing, subscription plans, and API token rates published on Claude.com. It returns structured data divided into Individual, Team, Enterprise, and API segments, along with billing notes and frequently asked questions. You can filter the response by tab segment and optionally include full feature comparison tables.

### Use cases

- Look up per-seat billing tiers and minimums for Team and Enterprise subscriptions.
- Retrieve token input, output, and prompt caching rates for Claude models.
- Display the current pricing FAQ and operational footnotes directly inside internal dashboards.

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

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds recording when the pricing data was extracted. |
| `faq[].question` | List of frequently asked questions and answers displayed on the pricing page. |
| `segments[].segment` | Identifier for the pricing section, such as individual, team_enterprise, or api. |
| `segments[].plans[].seats[].name` | Seat configuration options available for team and enterprise plans, including unit rates and minimum requirements. |
| `segments[].api_models[].name` | The model version name for developer inference endpoints, such as Sonnet 5.5. |
| `segments[].api_models[].prices[].usd_per_mtok` | Cost in US dollars per million tokens for model input, output, or prompt caching operations. |
| `segments[].platform_features[].cost_usd` | Hourly or unit cost in US dollars for supplementary platform tools such as Managed Agents or Code execution. |

### Notes

- Pass a specific tab name to `segment` (such as `individual`, `team_enterprise`, or `api`) to restrict results to a single pricing category.
- Set `include_comparison` to true to populate the `comparison` field with detailed feature matrix tables.
- Use [claude-com/get-page](/apis/claude-com/get-page) if you need raw page markup or text content beyond pricing data.
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/get-pricing.json`](../../../catalog/models/claude-com/get-pricing.json) · Store page: https://www.sandbase.ai/model/claude-com/get-pricing
