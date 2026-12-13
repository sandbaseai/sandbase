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

This endpoint returns an investor's profile and track record, including rounds led or joined, preferred sectors and stages, and frequent co-investors. It requires an investor identifier, name, or website domain to execute the lookup. Coverage is limited to funding activity recorded from 2026 onward.

### Use cases

- Look up whether an investor typically leads or follows in funding rounds.
- Identify an investor's most frequent co-investors across recent deals.
- Check the stage and sector preferences of an investor based on 2026 onward funding activity.
- Review the most recent rounds joined by a specific venture firm.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response objects returned for the queried operation. |
| `alexandria[].alexandriaId` | A unique internal identifier string for the execution record. |
| `alexandria[].capability` | The capability name that executed the request, in this case 'investors/profile'. |
| `alexandria[].error.code` | A short machine-readable error classification string, such as 'not_found'. |
| `alexandria[].error.message` | A plain text explanation of the error along with suggested alternative inputs. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 404. |
| `alexandria[].provider` | The data provider that handled the request, here 'fireround'. |
| `alexandria[].providerRequestId` | A unique identifier string assigned by the provider to trace the specific request. |

### Notes

- Accepts an investor slug (like `sequoia`), an investor name, or their website domain; you can locate valid slugs via [fireround/investors-search](/apis/fireround/investors-search) or [fireround/investors-top](/apis/fireround/investors-top).
- Tracks rounds announced from 2026 onward; it will not return complete historical portfolios or pre-2026 deals.
- If the provided identifier or domain does not match any tracked entity, the API returns a 404 status object in the `error` field.
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-profile.json`](../../../catalog/models/fireround/investors-profile.json) · Store page: https://www.sandbase.ai/model/fireround/investors-profile
