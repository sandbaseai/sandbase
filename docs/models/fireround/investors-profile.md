# Fireround Investors Profile API: pricing, parameters and code examples

`fireround/investors-profile` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One investor's track record on Fireround, which covers rounds from 2026 onward: the rounds it led and joined, the sectors and stages it backs, the investors it co-invests with, and its newest rounds with its role in…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/investors-profile", "id": "firecrawl:series_b:2026-09-22"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/investors-profile', {'id': 'firecrawl:series_b:2026-09-22'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/investors-profile", {
  "id": "firecrawl:series_b:2026-09-22"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/investors-profile", sandbase.Params{
	"id": "firecrawl:series_b:2026-09-22",
})
```

Same call via the path form: `POST /v1/api/fireround/investors-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | The investor's id from investors/search or investors/top, for example `sequoia` or `andreessen-horowitz`; its name or site as written (`Andreessen Horowitz`, `a16z.com`) works too.  |

## Details

One investor's profile.

### When to use

One investor's track record on Fireround, which covers rounds from 2026 onward: the rounds it led and joined, the sectors and stages it backs, the investors it co-invests with, and its newest rounds with its role in each. Takes the id from investors/search or investors/top, or the investor's name. Coverage limit: Fireround tracks rounds announced from 2026 onward. It holds a few thousand companies, most of them startups that raised in 2026, and earlier rounds only for some of those. Most companies, and most rounds before 2026, are not on record, so a lookup of an arbitrary company's full funding history, its pre-2026 rounds, an investor's whole portfolio or acquisitions usually returns nothing here; use a company-data provider with historical funding coverage for those.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/investors-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "firecrawl:series_b:2026-09-22"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | The investor's id from investors/search or investors/top, for example `sequoia` or `andreessen-horowitz`; its name or site as written (`Andreessen Horowitz`, `a16z.com`) works too. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0c96ffade746793d5fd301662bbc028c0245beefc916d504dbd04df3080d868d",
      "capability": "investors/profile",
      "error": {
        "code": "not_found",
        "message": "fireround: No investor matches that name or site; try the site, or the id from investors/search.",
        "status": 404
      },
      "feedbackRef": "aBwKhstQSPA",
      "feedbackToken": "v1.WyIwYzk2ZmZhZGU3NDY3OTNkNWZkMzAxNjYyYmJjMDI4YzAyNDViZWVmYzkxNmQ1MDRkYmQwNGRmMzA4MGQ4NjhkIiwiZmlyZXJvdW5kIiwiaW52ZXN0b3JzL3Byb2ZpbGUiLDE3OTcxNTA1NTZd.NsSrH...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "fireround",
      "providerRequestId": "40ea52f1-31f4-4f41-8cad-499cacca3d87"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-profile.json`](../../../catalog/models/fireround/investors-profile.json) · Store page: https://www.sandbase.ai/model/fireround/investors-profile
