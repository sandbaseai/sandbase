# Fireround Investors Search API: pricing, parameters and code examples

`fireround/investors-search` · data API · Fireround · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find a venture investor or fund by name, or list the investors with the most rounds on record: how many rounds a firm led and joined and its newest round.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns a paginated list of venture investors and funds matching a search term or sorted by round activity. It accepts an optional name or domain query along with pagination and sorting controls.

### Use cases

- Search for a venture capital firm by name or website domain to find its identifier.
- List the most active lead investors ranked by total deals led since 2026.
- Retrieve the most recently announced funding round associated with an investor.
- Obtain an investor ID to look up full portfolio details in the investor profile endpoint.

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

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique slug identifier for the investor, used to query profile endpoints. |
| `data[].name` | Display name of the investor or venture fund. |
| `data[].domain` | Primary website domain for the investment firm. |
| `data[].rounds_led` | Total count of funding rounds on record where this firm was the lead investor. |
| `data[].rounds_participated` | Total count of recorded funding rounds where the firm participated without leading. |
| `data[].rounds_total` | Combined count of all led and participated funding rounds on record. |
| `data[].latest_round.announced_on` | Announcement date of the investor's newest recorded round in ISO 8601 (YYYY-MM-DD) format. |
| `data[].latest_round.company` | Name of the portfolio company in the investor's most recent round. |
| `data[].latest_round.stage` | Standardized funding stage of the most recent round, such as seed or series_a. |
| `next_page` | Page number for the subsequent batch of results, or null when on the final page. |

### Notes

- Coverage is limited to funding rounds announced from 2026 onward, so historical pre-2026 data and complete historical portfolios are not returned.
- Pagination is handled via `page` (starting at 1) and `limit` (between 1 and 100, defaulting to 20), with `next_page` returning `null` on the last page.
- When a search query yields no matches, the response includes a `did_you_mean` field containing up to three suggested name alternatives.
- Pass the returned `data[].id` to [fireround/investors-profile](/apis/fireround/investors-profile) to fetch detailed sector breakdowns and full portfolio lists.
- Data comes from Fireround and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fireround/investors-search.json`](../../../catalog/models/fireround/investors-search.json) · Store page: https://www.sandbase.ai/model/fireround/investors-search
