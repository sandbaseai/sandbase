# Fireround Investors Search API: pricing, parameters and code examples

`fireround/investors-search` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find a venture investor or fund by name, or list the investors with the most rounds on record: how many rounds a firm led and joined and its newest round.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/investors-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fireround/investors-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fireround/investors-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fireround/investors-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fireround/investors-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Part of the investor's name or site, for example `sequoia`, `khosla` or `a16z`.  |
| `page` | number |  | Page number, from 1.  |
| `sort` | string |  | led (rounds led, the default), rounds (every round it is named on), latest (its newest round first) or name.  |
| `limit` | number |  | Investors per page, 1 to 100. Defaults to 20.  |

## Details

One page of investors under `data`, with `total` and `next_page` beside it (null on the last page). When a name matched nothing, `did_you_mean` lists up to three near names (`id`, `name`) to retry with.

### When to use

Find a venture investor or fund by name, or list the investors with the most rounds on record: how many rounds a firm led and joined and its newest round. Use the returned id with investors/profile for its portfolio and sectors. Coverage limit: Fireround tracks rounds announced from 2026 onward. It holds a few thousand companies, most of them startups that raised in 2026, and earlier rounds only for some of those. Most companies, and most rounds before 2026, are not on record, so a lookup of an arbitrary company's full funding history, its pre-2026 rounds, an investor's whole portfolio or acquisitions usually returns nothing here; use a company-data provider with historical funding coverage for those.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fireround/investors-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Part of the investor's name or site, for example `sequoia`, `khosla` or `a16z`. |
| `sort` | string | No | led (rounds led, the default), rounds (every round it is named on), latest (its newest round first) or name. |
| `page` | number | No | Page number, from 1. |
| `limit` | number | No | Investors per page, 1 to 100. Defaults to 20. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "domain": "a16z.com",
      "id": "andreessen-horowitz",
      "latest_round": {
        "announced_on": "2026-12-11",
        "company": "Delightful AI",
        "company_url": "https://fireround.dev/companies/delightful",
        "stage": "seed",
        "stage_as_written": "seed"
      },
      "name": "Andreessen Horowitz",
      "rounds_led": 169,
      "rounds_participated": 184,
      "rounds_total": 353,
      "url": "https://fireround.dev/investors/andreessen-horowitz"
    }
  ],
  "next_page": 2,
  "total": 14197
}
```

### Notes

- Data comes from Fireround through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-search.json`](../../../catalog/models/fireround/investors-search.json) · Store page: https://www.sandbase.ai/model/fireround/investors-search
