# World Bank Indicators API: pricing, parameters and code examples

`world-bank/indicators` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/indicators"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/indicators', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/indicators", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/indicators", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/world-bank/indicators` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number; pass `next_page` from the previous output to continue.  |
| `query` | string |  | Words that must all appear in the indicator id or name. Omit or leave empty to list the scope.  |
| `per_page` | number |  | Rows per page (upstream `per_page`).  |
| `topic_id` | string |  | Topic id from `reference` (kind topic), e.g. 3 = Economy & Growth, 8 = Health. When given, `source_id` further restricts the topic's indicators to that database. Pattern: ^[0-9]{1,4}$.  |
| `source_id` | string |  | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |

## Details

List or search indicators (series) in one database or one topic. Without `query` the upstream page is returned as is (server-side `page`/`per_page`). With `query` the whole scope is fetched once (up to 20,000 rows) and filtered client-side, because the API has no keyword search: every whitespace-separated word must appear in the indicator id or name, case-insensitively; paging then applies to the filtered list. Defaults to World Development Indicators (source 2) when neither `source_id` nor `topic_id` is given.

### When to use

Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/indicators" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page number; pass `next_page` from the previous output to continue. |
| `per_page` | number | No | Rows per page (upstream `per_page`). |
| `query` | string | No | Words that must all appear in the indicator id or name. Omit or leave empty to list the scope. |
| `source_id` | string | No | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |
| `topic_id` | string | No | Topic id from `reference` (kind topic), e.g. 3 = Economy & Growth, 8 = Health. When given, `source_id` further restricts the topic's indicators to that database. Pattern: ^[0-9]{1,4}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": 2,
  "observed_at_ms": 1789999343328,
  "page": 1,
  "pages": 62,
  "per_page": 5,
  "query": null,
  "records": [
    {
      "indicator_id": "5.0.AMeanIncGr.All",
      "name": "Annualized Mean Income Growth (2004-2014)",
      "source_id": "37",
      "source_name": "LAC Equity Lab",
      "source_note": "The official indicator to monitor shared prosperity is the growth in real per capita income (or consumption) of the bottom 40 percent of the income (or consu...",
      "source_organization": "LAC Equity Lab tabulations of SEDLAC (CEDLAS and the World Bank) and World Development Indicators",
      "source_url": "https://data.worldbank.org/indicator/5.0.AMeanIncGr.All",
      "topics": [
        {
          "name": "Economy & Growth",
          "topic_id": "3"
        }
      ],
      "unit": null
    }
  ],
  "scope": "topic 3",
  "source_url": "https://api.worldbank.org/v2/topic/3/indicator?format=json&per_page=5&page=1",
  "total": 306,
  "warnings": []
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/indicators.json`](../../../catalog/models/world-bank/indicators.json) · Store page: https://www.sandbase.ai/model/world-bank/indicators
