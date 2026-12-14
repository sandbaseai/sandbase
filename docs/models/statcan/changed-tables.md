# Statistics Canada Changed Tables API: pricing, parameters and code examples

`statcan/changed-tables` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To see what was published on a given day, or to check whether a table was refreshed before re-reading it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/changed-tables", "date": "2026-10-23"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/changed-tables', {'date': '2026-10-23'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/changed-tables", {
  "date": "2026-10-23"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/changed-tables", sandbase.Params{
	"date": "2026-10-23",
})
```

Same call via the path form: `POST /v1/api/statcan/changed-tables` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Release day, YYYY-MM-DD (Eastern time). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Tables Statistics Canada released or updated on one day (WDS getChangedCubeList), titled from the table list: product id, table number, English and French title, frequency, release time and viewer URL. A day without releases (weekends, holidays) is a valid empty list with a note; a future date is invalid input.

### When to use

To see what was published on a given day, or to check whether a table was refreshed before re-reading it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/changed-tables" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-10-23"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | Yes | Release day, YYYY-MM-DD (Eastern time). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "count": 10,
  "date": "2026-10-23",
  "note": null,
  "observed_at_ms": 1797197044914,
  "source_url": "https://www150.statcan.gc.ca/t1/wds/rest/getChangedCubeList/2026-10-23",
  "tables": [
    {
      "frequency": "Monthly",
      "product_id": 10100132,
      "release_time": "2026-10-23T08:30",
      "table_id": "10-10-0132-01",
      "title_en": "Fisher commodity price index, United States dollar terms, Bank of Canada, monthly",
      "title_fr": "Indice Fisher des prix des produits de base, établi en dollars des États-Unis, Banque du Canada, mensuel",
      "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1010013201"
    }
  ]
}
```

### Notes

- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/changed-tables.json`](../../../catalog/models/statcan/changed-tables.json) · Store page: https://www.sandbase.ai/model/statcan/changed-tables
