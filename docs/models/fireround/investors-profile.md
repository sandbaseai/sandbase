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
  -d '{"model": "fireround/investors-profile", "id": "andreessen-horowitz"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/investors-profile', {'id': 'andreessen-horowitz'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/investors-profile", {
  "id": "andreessen-horowitz"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/investors-profile", sandbase.Params{
	"id": "andreessen-horowitz",
})
```

Same call via the path form: `POST /v1/api/fireround/investors-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | The investor's id from investors/search or investors/top, for example `sequoia` or `andreessen-horowitz`; its name or site as written (`Andreessen Horowitz`, `a16z.com`) works too.  |

## Details

Returns profile information and funding track record details for an individual investor, including recent investments, stage breakdown, and frequent co-investors. The endpoint accepts a single identifier, which can be an investor slug, company name, or domain name.

### Use cases

- Identify which other investment firms frequently co-invest alongside a specific venture firm.
- Evaluate an investor's stage and sector distribution based on their activity from 2026 onward.
- Inspect an investor's recent deals to determine whether they typically lead rounds or join as a participant.
- Retrieve high-level portfolio metrics such as total rounds led and estimated lead capital deployed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/investors-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "andreessen-horowitz"}'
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
  "co_investors": [
    {
      "id": "sequoia",
      "name": "Sequoia Capital",
      "shared_rounds": 34
    }
  ],
  "description": null,
  "domain": "a16z.com",
  "headquarters": null,
  "id": "andreessen-horowitz",
  "kind": "Venture capital",
  "name": "Andreessen Horowitz",
  "recent_rounds": [
    {
      "amount": {
        "as_written": "$41 million",
        "usd_millions": 41
      },
      "announced_on": "2026-12-09",
      "certainty": "announced",
      "company": "Hercules",
      "company_domain": "hercules.app",
      "company_url": "https://fireround.dev/companies/hercules-2",
      "earlier_round": false,
      "lead_investors": [
        "Anthropic"
      ],
      "role": "participant",
      "sector": "ai",
      "stage": "series_a",
      "stage_as_written": "Series A"
    }
  ],
  "sectors": [
    {
      "count": 67,
      "sector": "ai"
    }
  ],
  "stages": [
    {
      "count": 42,
      "stage": "series_b"
    }
  ],
  "totals": {
    "lead_share_usd_millions": 17572.302,
    "rounds_co_led": 48,
    "rounds_led": 90,
    "rounds_participated": 108
  },
  "url": "https://fireround.dev/investors/andreessen-horowitz"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `co_investors[].shared_rounds` | The integer number of tracked funding rounds shared between this investor and the listed co-investor. |
| `recent_rounds[].amount.usd_millions` | The total funding round amount converted to millions of US dollars. |
| `recent_rounds[].announced_on` | The date the funding round was announced, in YYYY-MM-DD format. |
| `recent_rounds[].role` | The investor's role in the specific round, such as `lead` or `participant`. |
| `sectors[].count` | The integer count of tracked investments the firm has made within the specified sector. |
| `stages[].stage` | The normalized stage code for categorized investments, such as `series_a` or `series_b`. |
| `totals.lead_share_usd_millions` | The estimated aggregate capital share deployed as a lead investor, represented in millions of US dollars. |
| `totals.rounds_led` | The total number of rounds in the database where this investor served as a lead. |

### Notes

- To obtain a valid `id`, look up firms using [fireround/investors-search](/apis/fireround/investors-search) or browse leading firms via [fireround/investors-top](/apis/fireround/investors-top).
- Coverage is focused on funding events announced from 2026 onward, meaning complete historical portfolios and pre-2026 rounds are generally not present.
- The `id` parameter accepts Fireround investor slugs (such as `andreessen-horowitz`), formal firm names, or primary domains (such as `a16z.com`).
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-profile.json`](../../../catalog/models/fireround/investors-profile.json) · Store page: https://www.sandbase.ai/model/fireround/investors-profile
