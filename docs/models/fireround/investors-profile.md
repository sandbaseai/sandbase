# Fireround Investors Profile API: pricing, parameters and code examples

`fireround/investors-profile` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One investor's track record on Fireround, which covers rounds from 2026 onward: the rounds it led and joined, the sectors and stages it backs, the investors it co-invests with, and its newest rounds with its role in…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "khosla",
  "name": "Khosla Ventures",
  "domain": "khoslaventures.com",
  "url": "https://fireround.dev/investors/khosla",
  "kind": "Venture capital",
  "description": null,
  "headquarters": null,
  "totals": {
    "rounds_led": 15,
    "rounds_co_led": 8,
    "rounds_participated": 13,
    "lead_share_usd_millions": 693.167
  },
  "sectors": [
    {
      "sector": "ai",
      "count": 7
    }
  ],
  "stages": [
    {
      "stage": "series_a",
      "count": 9
    }
  ],
  "co_investors": [
    {
      "id": "sequoia",
      "name": "Sequoia Capital",
      "shared_rounds": 5
    }
  ],
  "recent_rounds": [
    {
      "company": "Oratomic",
      "company_domain": "oratomic.com",
      "company_url": "https://fireround.dev/companies/oratomic",
      "stage": "series_b",
      "stage_as_written": "Series B",
      "amount": {
        "usd_millions": 475,
        "as_written": "475 million dollars"
      },
      "announced_on": "2026-10-08",
      "role": "lead",
      "certainty": "announced",
      "lead_investors": [
        "Spark Capital"
      ],
      "sector": "quantum",
      "earlier_round": false
    }
  ]
}
```

### Notes

- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-profile.json`](../../../catalog/models/fireround/investors-profile.json) · Store page: https://www.sandbase.ai/model/fireround/investors-profile
