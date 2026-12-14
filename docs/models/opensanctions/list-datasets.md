# OpenSanctions List Datasets API: pricing, parameters and code examples

`opensanctions/list-datasets` · data API · OpenSanctions · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To discover dataset names for search_entities (datasets / scope) and get_dataset.

## Pricing

- **$0.01 per call** (USD)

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "datasets": [
    {
      "collections": [
        "default"
      ],
      "dataset": "us_ofac_sdn",
      "deprecated": false,
      "entity_count": 72739,
      "hidden": false,
      "index_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261004201005-mwi/index.json",
      "last_change": "2026-10-02T16:10:04",
      "last_export": "2026-10-04T20:10:05",
      "publisher": {
        "country": "us",
        "country_label": "United States",
        "name": "Office of Foreign Assets Control",
        "official": true
      },
      "summary": "The primary United States' sanctions list, specially designated nationals (SDN) part.\n",
      "tags": [
        "list.sanction"
      ],
      "target_count": 20451,
      "title": "US OFAC Specially Designated Nationals (SDN) List",
      "type": "source",
      "url": "https://www.opensanctions.org/datasets/us_ofac_sdn/",
      "version": "20261004201005-mwi"
    }
  ],
  "next_continuation": null,
  "observed_at_ms": 1791150987446,
  "offset": 0,
  "run_time": "2026-10-04T21:46:26",
  "source_url": "https://data.opensanctions.org/datasets/latest/index.json",
  "total": 3
}
```

### Notes

- Data comes from OpenSanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/opensanctions/list-datasets.json`](../../../catalog/models/opensanctions/list-datasets.json) · Store page: https://www.sandbase.ai/model/opensanctions/list-datasets
