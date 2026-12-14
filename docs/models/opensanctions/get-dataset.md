# OpenSanctions Get Dataset API: pricing, parameters and code examples

`opensanctions/get-dataset` · data API · OpenSanctions · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

With a dataset name from list_datasets, search facets or an entity's data sources.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns comprehensive metadata, update schedules, publisher details, and bulk download file links for a specific OpenSanctions dataset or collection. It requires a single dataset identifier, such as a source key or collection name. Use this endpoint to inspect dataset coverage or retrieve direct download URLs for offline entity processing.

### Use cases

- Verify when a specific sanctions or PEP list was last updated before running automated compliance checks.
- Retrieve direct bulk download URLs and checksums for FollowTheMoney JSON or Senzing data files.
- Inspect the total entity and target counts for a given regulatory source.
- Look up publisher details and official source URLs for auditing data provenance.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "delta_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261213201005-krh/delta.json",
  "deprecated": false,
  "description": "As part of its enforcement efforts, OFAC publishes a list of individuals and\ncompanies owned or controlled by, or acting for or on behalf of, targeted\ncountr...",
  "entity_count": 73279,
  "hidden": false,
  "index_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261213201005-krh/index.json",
  "issue_count": 0,
  "last_change": "2026-12-10T16:10:04",
  "last_export": "2026-12-13T20:10:05",
  "observed_at_ms": 1797196977095,
  "publisher": {
    "acronym": "OFAC",
    "country": "us",
    "country_label": "United States",
    "description": "OFAC is a division of the United States Department of the Treasury that administers and enforces economic and trade sanctions based on US foreign policy and ...",
    "name": "Office of Foreign Assets Control",
    "official": true,
    "url": "https://ofac.treasury.gov/"
  },
  "resources": [
    {
      "checksum": "1c541001d5ab08b4a50b30d1b2cf485e7658e4cd",
      "mime_type": "application/json+ftm",
      "name": "entities.ftm.json",
      "size": 53766724,
      "title": "FollowTheMoney entities",
      "url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261213201005-krh/entities.ftm.json"
    }
  ],
  "source_url": "https://www.treasury.gov/resource-center/sanctions/Pages/default.aspx",
  "statistics_url": "https://data.opensanctions.org/artifacts/us_ofac_sdn/20261213201005-krh/statistics.json",
  "summary": "The primary United States' sanctions list, specially designated nationals (SDN) part.\n",
  "tags": [
    "list.sanction"
  ],
  "target_count": 20616,
  "thing_count": 38538,
  "title": "US OFAC Specially Designated Nationals (SDN) List",
  "type": "source",
  "updated_at": "2026-12-13T20:10:05",
  "url": "https://www.opensanctions.org/datasets/us_ofac_sdn/",
  "version": "20261213201005-krh"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `dataset` | The unique identifier name of the dataset. |
| `title` | The formal name of the dataset or sanctions list. |
| `version` | The specific build or release version identifier for the dataset snapshot. |
| `last_export` | The ISO 8601 timestamp indicating when the dataset export was generated. |
| `entity_count` | The total number of entity records contained within the dataset. |
| `target_count` | The number of entities in the dataset identified specifically as sanctions or watch list targets. |
| `coverage.frequency` | The cadence at which the source data is scheduled for refresh, such as daily. |
| `publisher.name` | The full name of the organization or government body publishing the source data. |
| `resources[].url` | The absolute URL pointing to a downloadable bulk export file. |
| `resources[].size` | The size of the downloadable resource file expressed in bytes. |

### Notes

- The dataset parameter must match the pattern ^[a-z0-9_]{2,80}$, using dataset identifiers discoverable via [opensanctions/list-datasets](/apis/opensanctions/list-datasets).
- Downloadable artifacts in resources[] vary by dataset and include FollowTheMoney JSON, plain text target names, and Senzing format files.
- Entity references retrieved from search results in [opensanctions/search-entities](/apis/opensanctions/search-entities) can be traced back to their originating dataset using this endpoint.
- Data comes from OpenSanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/opensanctions/get-dataset.json`](../../../catalog/models/opensanctions/get-dataset.json) · Store page: https://www.sandbase.ai/model/opensanctions/get-dataset
