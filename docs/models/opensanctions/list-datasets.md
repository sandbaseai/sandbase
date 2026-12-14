# OpenSanctions List Datasets API: pricing, parameters and code examples

`opensanctions/list-datasets` · data API · OpenSanctions · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To discover dataset names for search_entities (datasets / scope) and get_dataset.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opensanctions/list-datasets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('opensanctions/list-datasets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("opensanctions/list-datasets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "opensanctions/list-datasets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/opensanctions/list-datasets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive substring match on dataset name, title, summary and publisher name.  |
| `type` | string |  | Type.  |
| `collection` | string |  | Only datasets that belong to this collection (sanctions, peps, default, ...). Pattern: ^[a-z0-9_]{2,80}$.  |
| `continuation` | string |  | Pattern: ^[0-9]{1,5}$.  |

## Details

The OpenSanctions dataset catalogue from the public data mirror: every source, collection and external dataset with publisher, entity counts, last change and export timestamps and version. Filter by free text, type or parent collection; 20 per page.

### When to use

To discover dataset names for search_entities (datasets / scope) and get_dataset.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/opensanctions/list-datasets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `collection` | string | No | Only datasets that belong to this collection (sanctions, peps, default, ...). Pattern: ^[a-z0-9_]{2,80}$. |
| `continuation` | string | No | Pattern: ^[0-9]{1,5}$. |
| `q` | string | No | Case-insensitive substring match on dataset name, title, summary and publisher name. |
| `type` | string | No | Type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "datasets": [
    {
      "collections": [
        "default"
      ],
      "dataset": "us_fed_enforcements",
      "deprecated": false,
      "entity_count": 10662,
      "hidden": false,
      "index_url": "https://data.opensanctions.org/artifacts/us_fed_enforcements/20261213193104-inm/index.json",
      "last_change": "2026-12-11T19:32:36",
      "last_export": "2026-12-13T19:31:04",
      "publisher": {
        "country": "us",
        "country_label": "United States",
        "name": "Federal Reserve Board",
        "official": true
      },
      "summary": "Enforcement actions against entities and individuals for violations of laws, rules, or regulations\n",
      "tags": [
        "sector.banking"
      ],
      "target_count": 1548,
      "title": "US Federal Reserve Enforcement Actions",
      "type": "source",
      "url": "https://www.opensanctions.org/datasets/us_fed_enforcements/",
      "version": "20261213193104-inm"
    }
  ],
  "next_continuation": "20",
  "observed_at_ms": 1797196976431,
  "offset": 0,
  "run_time": "2026-12-13T21:20:41",
  "source_url": "https://data.opensanctions.org/datasets/latest/index.json",
  "total": 523
}
```

### Notes

- Data comes from OpenSanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/opensanctions/list-datasets.json`](../../../catalog/models/opensanctions/list-datasets.json) · Store page: https://www.sandbase.ai/model/opensanctions/list-datasets
