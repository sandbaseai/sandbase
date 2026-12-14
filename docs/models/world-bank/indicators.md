# World Bank Indicators API: pricing, parameters and code examples

`world-bank/indicators` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns a paginated list of World Bank statistical indicator series filtered by database or topic. All parameters are optional; leaving them blank defaults to the World Development Indicators database (source 2). You can provide keywords to filter indicators by name or identifier, or specify source and topic identifiers to narrow the catalog.

### Use cases

- Find indicator identifiers required to fetch time-series statistics in the data API.
- List all indicators classified under a specific developmental topic such as health or agriculture.
- Browse the full catalog of statistical series available within a specific database source like International Debt Statistics.
- Search for specific economic metrics by keyword across series names and identifiers.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": 2,
  "observed_at_ms": 1797196889304,
  "page": 1,
  "pages": 30,
  "per_page": 50,
  "query": null,
  "records": [
    {
      "indicator_id": "AG.CON.FERT.PT.ZS",
      "name": "Fertilizer consumption (% of fertilizer production)",
      "source_id": "2",
      "source_name": "World Development Indicators",
      "source_note": "Fertilizer consumption measures the quantity of plant nutrients and is calculated as production plus imports minus exports. Fertilizer products cover nitroge...",
      "source_organization": "FAO electronic files and web site, Food and Agriculture Organization of the United Nations (FAO), publisher: Food and Agriculture Organization of the United ...",
      "source_url": "https://data.worldbank.org/indicator/AG.CON.FERT.PT.ZS",
      "topics": [
        {
          "name": "Agriculture & Rural Development",
          "topic_id": "1"
        }
      ],
      "unit": null
    }
  ],
  "scope": "source 2",
  "source_url": "https://api.worldbank.org/v2/indicator?format=json&source=2&per_page=50&page=1",
  "total": 1498,
  "warnings": [
    "no source_id or topic_id given; World Development Indicators (source 2) was listed. Pass source_id to list another database."
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].indicator_id` | The unique string identifier for the series, used when querying indicator metadata or observations. |
| `records[].name` | The full descriptive title of the indicator, often including measurement units in parentheses. |
| `records[].source_id` | The numerical database source identifier as a string, matching the queried source. |
| `records[].source_note` | A detailed explanation of the indicator definition, methodology, and measurement boundaries. |
| `records[].topics[].topic_id` | The numerical identifier for a broad subject category assigned to the indicator. |
| `records[].topics[].name` | The name of the assigned thematic category, such as Climate Change or Agriculture & Rural Development. |
| `total` | The total number of indicators matching the given query, database, or topic parameters. |
| `next_page` | The next 1-based page number to request, or null if there are no subsequent records. |

### Notes

- When neither `source_id` nor `topic_id` is supplied, the API defaults to source 2 (World Development Indicators).
- Pagination is 1-based; pass the returned `next_page` value into `page` to retrieve subsequent records alongside the configured `per_page` size.
- Keyword matching with `query` requires every whitespace-separated word to be present in the indicator ID or name (case-insensitive).
- Topic identifiers can be discovered using [world-bank/reference](/apis/world-bank/reference), while full details for a chosen metric can be retrieved via [world-bank/indicator](/apis/world-bank/indicator).
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/indicators.json`](../../../catalog/models/world-bank/indicators.json) · Store page: https://www.sandbase.ai/model/world-bank/indicators
