# Fireround Companies Profile API: pricing, parameters and code examples

`fireround/companies-profile` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One recently funded startup's profile and venture funding, when Fireround holds it: its headquarters (location), its sector, what the company does, its total raised (announced and reported rounds), its valuation…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns profile details and venture funding records for a single company, including its location, sector, total capital raised, valuation history, funding rounds, and participating investors. It requires an identifier such as the company domain, Fireround company ID, name, or URL.

### Use cases

- Look up a startup's headquarters location, sector categorization, and primary business description.
- Retrieve a company's total capital raised alongside its latest and historical valuations.
- Inspect individual funding rounds ordered newest first, including amounts, lead investors, and primary announcement sources.
- Identify which venture firms have invested in or led funding rounds for a specific company.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "a leader in agentic infrastructure and open source Postgres development platform",
  "domain": "supabase.com",
  "headquarters": "San Francisco",
  "id": "supabase",
  "investors": [
    {
      "domain": "coatue.com",
      "id": "coatue",
      "name": "Coatue",
      "rounds_led": 2,
      "rounds_participated": 5,
      "url": "https://fireround.dev/investors/coatue"
    }
  ],
  "latest_round": {
    "amount": {
      "as_written": "US$150 million",
      "usd_millions": 150
    },
    "announced_on": "2026-10-02",
    "certainty": "announced",
    "earlier_round": false,
    "lead_investors": [
      "GIC"
    ],
    "other_investors": [
      "CapitalG"
    ],
    "primary_source": "https://www.prnewswire.com/news-releases/supabase-announces-150m-in-new-funding-and-turso-acquisition-302896752.html",
    "stage": "growth",
    "stage_as_written": "growth equity",
    "valuation": {
      "as_written": "US$10.65 billion",
      "basis": "unknown",
      "usd_millions": 10650
    }
  },
  "name": "Supabase",
  "rounds": [
    {
      "amount": {
        "as_written": "US$150 million",
        "usd_millions": 150
      },
      "announced_on": "2026-10-02",
      "certainty": "announced",
      "earlier_round": false,
      "lead_investors": [
        "GIC"
      ],
      "other_investors": [
        "CapitalG"
      ],
      "primary_source": "https://www.prnewswire.com/news-releases/supabase-announces-150m-in-new-funding-and-turso-acquisition-302896752.html",
      "stage": "growth",
      "stage_as_written": "growth equity",
      "valuation": {
        "as_written": "US$10.65 billion",
        "basis": "unknown",
        "usd_millions": 10650
      }
    }
  ],
  "sector": "ai infrastructure",
  "stated_total_raised": {
    "as_written": "over $1 billion",
    "exceeds_rounds_sum": false,
    "quote": "bringing total capital raised to over $1 billion",
    "rounds_sum_usd_millions": 996,
    "source": "https://supabase.com/blog/supabase-series-f",
    "stage": "series_d_plus",
    "stage_as_written": "Series F",
    "stated_on": "2026-06-04",
    "usd_millions": 1000
  },
  "total_raised_usd_millions": 1146,
  "url": "https://fireround.dev/companies/supabase",
  "valuation_history": {
    "latest": {
      "announced_on": "2026-10-02",
      "as_written": "US$10.65 billion",
      "basis": "unknown",
      "certainty": "announced",
      "stage": "growth",
      "stage_as_written": "growth equity",
      "usd_millions": 10650
    },
    "stated": [
      {
        "announced_on": "2026-10-02",
        "as_written": "US$10.65 billion",
        "basis": "unknown",
        "certainty": "announced",
        "stage": "growth",
        "stage_as_written": "growth equity",
        "usd_millions": 10650
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `headquarters` | The city or geographic location where the company is based. |
| `total_raised_usd_millions` | The cumulative total capital raised across recorded funding rounds, expressed in millions of US dollars. |
| `latest_round.amount.usd_millions` | The numeric funding amount for the company's most recent round, normalized in millions of US dollars. |
| `latest_round.lead_investors[]` | Names of venture firms or organizations that led the company's most recent funding round. |
| `rounds[].announced_on` | The date when the funding round was announced, in ISO 8601 YYYY-MM-DD format. |
| `rounds[].primary_source` | The URL of the official announcement, press release, or company blog post for the round. |
| `investors[].rounds_led` | The total number of recorded funding rounds for this company led by the investor. |
| `valuation_history.latest.usd_millions` | The most recent company valuation on record, represented in millions of US dollars. |

### Notes

- The target company can be passed via the `id` parameter as a domain (`supabase.com`), Fireround ID (`supabase`), display name, or URL; the parameter aliases `company`, `domain`, `name`, and `url` are also accepted.
- Coverage is focused on rounds announced from 2026 onward, meaning pre-2026 rounds and older startups without 2026 activity will generally return empty results.
- If you only have a company name and need its verified domain or ID, locate it first using [fireround/companies-search](/apis/fireround/companies-search).
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/companies-profile.json`](../../../catalog/models/fireround/companies-profile.json) · Store page: https://www.sandbase.ai/model/fireround/companies-profile
