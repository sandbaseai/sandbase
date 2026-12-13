# Clarity Elections List Elections API: pricing, parameters and code examples

`clarity-elections/list-elections` · data API · Clarity Elections · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find the election id of a county's or state's election (e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/list-elections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clarity-elections/list-elections', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clarity-elections/list-elections", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clarity-elections/list-elections", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clarity-elections/list-elections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over…  |
| `state` | string |  | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$.  |
| `county` | string |  | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site.  |

## Details

Elections a Clarity ENR site lists, newest first: election id, name, date and results URL. A state site (state only, e.g. IA) or a county site (state plus county, e.g. NJ + Cumberland). One GET of elections.json.

### When to use

Find the election id of a county's or state's election (e.g. the 2026 General Election) before get_results, or check whether a jurisdiction publishes on Clarity at all (not_found when it has no Clarity site).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clarity-elections/list-elections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `county` | string | No | County path segment exactly as the site writes it after the state (case-sensitive), e.g. Cumberland, Black_Hawk; spaces become underscores. Omit for a state-level site. |
| `state` | string | No | Two-letter US state code of the Clarity site, e.g. IA (a state site) or NJ with county Cumberland (a county site). Case-insensitive. Pattern: ^[A-Za-z]{2}$. |
| `url` | string | No | A pasted results.enr.clarityelections.com URL such as https://results.enr.clarityelections.com/NJ/Cumberland/127562/web.345435/#/summary; state, county and election id are read from its path. Takes precedence over state and county. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "de555fe3cb5ec7125a9e56ac3ba83de84378a56e58efa5bdbaa975f1f37c2f79",
      "capability": "elections/list_elections",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: state: pass state (two letters) or url",
        "status": 400
      },
      "feedbackRef": "aiWI5bhXKK6",
      "feedbackToken": "v1.WyJkZTU1NWZlM2NiNWVjNzEyNWE5ZTU2YWMzYmE4M2RlODQzNzhhNTZlNThlZmE1YmRiYWE5NzVmMWYzN2MyZjc5IiwicmVzdWx0cy1lbnItY2xhcml0eWVsZWN0aW9ucy1jb20iLCJlbGVjdGlvbnMvbG...",
      "provider": "results-enr-clarityelections-com",
      "providerRequestId": "25b95bfe-26bb-47c9-9a6c-3af0d051ceea",
      "workflowRunId": "25b95bfe-26bb-47c9-9a6c-3af0d051ceea"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Clarity Elections through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clarity-elections/list-elections.json`](../../../catalog/models/clarity-elections/list-elections.json) · Store page: https://www.sandbase.ai/model/clarity-elections/list-elections
