# OpenSanctions Get Dataset API: pricing, parameters and code examples

`opensanctions/get-dataset` · data API · OpenSanctions · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

With a dataset name from list_datasets, search facets or an entity's data sources.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opensanctions/get-dataset", "dataset": "us_ofac_sdn"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('opensanctions/get-dataset', {'dataset': 'us_ofac_sdn'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("opensanctions/get-dataset", {
  "dataset": "us_ofac_sdn"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "opensanctions/get-dataset", sandbase.Params{
	"dataset": "us_ofac_sdn",
})
```

Same call via the path form: `POST /v1/api/opensanctions/get-dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dataset` | string | yes | Dataset name (us_ofac_sdn, eu_fsf, sanctions, default, ...). Pattern: ^[a-z0-9_]{2,80}$.  |

## Details

Metadata of one OpenSanctions dataset or collection from the public data mirror: title, summary, publisher, coverage and change frequency, entity/target counts, version, timestamps and the downloadable bulk resources (FtM JSON, CSV, Senzing, names) with sizes and URLs.

### When to use

With a dataset name from list_datasets, search facets or an entity's data sources.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/opensanctions/get-dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataset": "us_ofac_sdn"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dataset` | string | Yes | Dataset name (us_ofac_sdn, eu_fsf, sanctions, default, ...). Pattern: ^[a-z0-9_]{2,80}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "children": [],
  "collections": [],
  "coverage": {
    "countries": [],
    "end": null,
    "frequency": "daily",
    "schedule": "0 */2 * * *",
    "start": "2015-12-05"
  },
  "dataset": "us_ofac_sdn",
  "delta_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261004201005-mwi/delta.json",
  "deprecated": false,
  "description": "As part of its enforcement efforts, OFAC publishes a list of individuals and\ncompanies owned or controlled by, or acting for or on behalf of, targeted\ncountr...",
  "entity_count": 72739,
  "hidden": false,
  "index_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261004201005-mwi/index.json",
  "issue_count": 0,
  "last_change": "2026-10-02T16:10:04",
  "last_export": "2026-10-04T20:10:05",
  "observed_at_ms": 1791150992105,
  "publisher": {
    "acronym": "OFAC",
    "country": "us",
    "country_label": "United States",
    "description": "OFAC is a divison of the United States Department of the Treasury that administers and enforces economic and trade sanctions based on US foreign policy and n...",
    "name": "Office of Foreign Assets Control",
    "official": true,
    "url": "https://www.treasury.gov/"
  },
  "resources": [
    {
      "checksum": "c883cd8d3d3104374b6f5ab29451cb0ef97f22b1",
      "mime_type": "application/json+ftm",
      "name": "entities.ftm.json",
      "size": 53288650,
      "title": "FollowTheMoney entities",
      "url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261004201005-mwi/entities.ftm.json"
    }
  ],
  "source_url": "https://www.treasury.gov/resource-center/sanctions/Pages/default.aspx",
  "statistics_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261004201005-mwi/statistics.json",
  "summary": "The primary United States' sanctions list, specially designated nationals (SDN) part.\n",
  "tags": [
    "list.sanction"
  ],
  "target_count": 20451,
  "thing_count": 38426,
  "title": "US OFAC Specially Designated Nationals (SDN) List",
  "type": "source",
  "updated_at": "2026-10-04T20:10:05",
  "url": "https://www.opensanctions.org/datasets/us_ofac_sdn/",
  "version": "20261004201005-mwi"
}
```

### Notes

- Data comes from OpenSanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/opensanctions/get-dataset.json`](../../../catalog/models/opensanctions/get-dataset.json) · Store page: https://www.sandbase.ai/model/opensanctions/get-dataset
