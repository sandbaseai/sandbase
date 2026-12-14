# OpenSanctions Get Entity API: pricing, parameters and code examples

`opensanctions/get-entity` · data API · OpenSanctions · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_entities, with an entity_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opensanctions/get-entity", "entity_id": "Q124822348"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('opensanctions/get-entity', {'entity_id': 'Q124822348'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("opensanctions/get-entity", {
  "entity_id": "Q124822348"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "opensanctions/get-entity", sandbase.Params{
	"entity_id": "Q124822348",
})
```

Same call via the path form: `POST /v1/api/opensanctions/get-entity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | OpenSanctions entity id or a full https://www.opensanctions.org/entities/<id>/ URL.  |

## Details

The OpenSanctions Get Entity API returns the comprehensive public profile of an individual or organization, including names, source descriptions, datasets, properties, and structured relationship tables like sanctions and directorships. It requires a single `entity_id` parameter, which accepts canonical IDs, source-specific identifiers, or full OpenSanctions entity profile URLs.

### Use cases

- Retrieve complete sanction and directorship records for an entity found via search.
- Verify aliases and original script spellings (e.g., Cyrillic) across multiple source registers.
- Inspect the exact government source datasets and reference IDs associated with a sanctioned target.
- Map corporate control by extracting related assets, directorships, and ownership percentages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/opensanctions/get-entity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "Q124822348"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | OpenSanctions entity id or a full https://www.opensanctions.org/entities/<id>/ URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_equivalent_url": "https://api.opensanctions.org/entities/Q124822348?nested=true",
  "datasets": [
    {
      "dataset": "nz_russia_sanctions",
      "name": "New Zealand Russia Sanctions",
      "official": true,
      "publisher_country": "New Zealand",
      "publisher_name": "Ministry of Foreign Affairs and Trade",
      "summary": "The New Zealand government's list of people and companies sanctioned in relation to the Russian attack on Ukraine.",
      "target_count": 1902,
      "url": "https://www.opensanctions.org/datasets/nz_russia_sanctions/"
    }
  ],
  "description": "Mikhail Evgenievich PUTIN is a citizen of Russia, who is sanctioned and a person of interest. View the full profile and source data on OpenSanctions.",
  "descriptions": [
    {
      "dataset": "au_dfat_sanctions",
      "dataset_name": "Australian Sanctions Consolidated List",
      "date": "2023-04-20T12:10:15",
      "text": "Deputy Chairman of the Management Board of Sogaz Insurance and Gazprom, and relative of President Putin"
    }
  ],
  "entity_id": "Q124822348",
  "first_seen": "2022-08-02T18:12:33",
  "last_change": "2026-11-16T09:16:10",
  "last_processed": "2026-12-02T06:43:12",
  "name": "Mikhail Evgenievich PUTIN",
  "observed_at_ms": 1797196976063,
  "properties": [
    {
      "label": "Name",
      "source_count": 9,
      "value_count": 9,
      "values": [
        "Mikhail Evgenievich PUTIN"
      ]
    }
  ],
  "relationships": [
    {
      "columns": [
        "Country"
      ],
      "more_count": null,
      "more_url": null,
      "property": "sanctions",
      "rows": [
        {
          "cells": [
            {
              "href": null,
              "text": "Canada"
            }
          ]
        }
      ],
      "title": "Sanctions"
    }
  ],
  "requested_id": "Q124822348",
  "schema_org_type": "Person",
  "source_ids": [
    "ca-sema-news-9ca5b95a83742ef42e305c66e5315414f8bbb4da"
  ],
  "topics": [
    "Sanctioned"
  ],
  "url": "https://www.opensanctions.org/entities/Q124822348/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `entity_id` | Canonical OpenSanctions identifier for the entity as a string. |
| `schema_org_type` | Schema.org entity type classification, such as 'Person' or 'Organization'. |
| `topics[]` | Categorical tags assigned to the entity, such as 'Sanctioned' or 'Person of interest'. |
| `datasets[].dataset` | Unique slug identifier for an underlying dataset that references this entity. |
| `descriptions[].date` | Timestamp in ISO 8601 format when the source description was recorded. |
| `properties[].label` | Display name of an entity attribute, such as 'Name', 'Alias', or 'First name'. |
| `properties[].values[]` | Array of string values recorded for the given property across sources. |
| `relationships[].title` | Category name for structured association tables, such as 'Sanctions' or 'Directorships'. |
| `source_ids[]` | List of original record identifiers assigned by source publishers and registries. |
| `last_change` | ISO 8601 timestamp marking the most recent modification to the entity's data. |

### Notes

- The `entity_id` parameter accepts canonical IDs (e.g., Q124822348, NK-...), source-specific IDs (e.g., ofac-35096), or full URLs, which the API resolves to the canonical record.
- Typically invoked following an initial lookup performed with [opensanctions/search-entities](/apis/opensanctions/search-entities).
- Individual dataset information listed in the `datasets` array can be explored further using [opensanctions/get-dataset](/apis/opensanctions/get-dataset).
- Data comes from OpenSanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/opensanctions/get-entity.json`](../../../catalog/models/opensanctions/get-entity.json) · Store page: https://www.sandbase.ai/model/opensanctions/get-entity
