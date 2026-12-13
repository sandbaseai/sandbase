# Fireround Companies Profile API: pricing, parameters and code examples

`fireround/companies-profile` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One recently funded startup's profile and venture funding, when Fireround holds it: its headquarters (location), its sector, what the company does, its total raised (announced and reported rounds), its valuation…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/companies-profile", "id": "supabase.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/companies-profile', {'id': 'supabase.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/companies-profile", {
  "id": "supabase.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/companies-profile", sandbase.Params{
	"id": "supabase.com",
})
```

Same call via the path form: `POST /v1/api/fireround/companies-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | The company's domain or its id from companies/search, for example `supabase.com` or `supabase`; its name as written (`Supabase`) works too. Also accepted under company, domain, name or url, including a fireround…  |

## Details

One company's profile and funding: where it is headquartered, its sector, what it does, its total raised, its valuations, every round and every investor.

### When to use

One recently funded startup's profile and venture funding, when Fireround holds it: its headquarters (location), its sector, what the company does, its total raised (announced and reported rounds), its valuation (latest and every stated one), every round newest first with its leads and official announcement, and every investor on them, leads first. Use for questions like "where is TypeSafe AI headquartered and what does it do", "tell me about Supabase's funding", "what is Ramp valued at" or "who has invested in Ramp". Takes the company's domain or its id from companies/search. Coverage limit: Fireround tracks rounds announced from 2026 onward. It holds a few thousand companies, most of them startups that raised in 2026, and earlier rounds only for some of those. Most companies, and most rounds before 2026, are not on record, so a lookup of an arbitrary company's full funding history, its pre-2026 rounds, an investor's whole portfolio or acquisitions usually returns nothing here; use a company-data provider with historical funding coverage for those.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/companies-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "supabase.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | The company's domain or its id from companies/search, for example `supabase.com` or `supabase`; its name as written (`Supabase`) works too. Also accepted under company, domain, name or url, including a fireround company URL. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "supabase",
  "name": "Supabase",
  "domain": "supabase.com",
  "url": "https://fireround.dev/companies/supabase",
  "description": "a leader in agentic infrastructure and open source Postgres development platform",
  "sector": "ai infrastructure",
  "headquarters": "San Francisco",
  "total_raised_usd_millions": 916,
  "latest_round": {
    "stage": "growth",
    "stage_as_written": "growth equity",
    "amount": {
      "usd_millions": 150,
      "as_written": "US$150 million"
    },
    "announced_on": "2026-10-02",
    "certainty": "announced",
    "lead_investors": [
      "GIC"
    ],
    "other_investors": [
      "IronArc"
    ],
    "primary_source": "https://www.prnewswire.com/news-releases/supabase-announces-150m-in-new-funding-and-turso-acquisition-302896752.html",
    "earlier_round": false
  },
  "rounds": [
    {
      "stage": "growth",
      "stage_as_written": "growth equity",
      "amount": {
        "usd_millions": 150,
        "as_written": "US$150 million"
      },
      "announced_on": "2026-10-02",
      "certainty": "announced",
      "lead_investors": [
        "GIC"
      ],
      "other_investors": [
        "IronArc"
      ],
      "primary_source": "https://www.prnewswire.com/news-releases/supabase-announces-150m-in-new-funding-and-turso-acquisition-302896752.html",
      "earlier_round": false
    }
  ],
  "investors": [
    {
      "id": "peak-xv",
      "name": "Peak XV Partners",
      "domain": "peakxv.com",
      "url": "https://fireround.dev/investors/peak-xv",
      "rounds_led": 2,
      "rounds_participated": 1
    }
  ]
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/companies-profile.json`](../../../catalog/models/fireround/companies-profile.json) · Store page: https://www.sandbase.ai/model/fireround/companies-profile
