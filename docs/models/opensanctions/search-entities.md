# OpenSanctions Search Entities API: pricing, parameters and code examples

`opensanctions/search-entities` · data API · OpenSanctions · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find an entity_id for get_entity, or to browse a dataset or program with filters only (no q).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opensanctions/search-entities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('opensanctions/search-entities', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("opensanctions/search-entities", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "opensanctions/search-entities", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/opensanctions/search-entities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Free-text name query. Optional when at least one filter is given.  |
| `scope` | string |  | Dataset or collection to search within (default: the site's 'default' collection). Pattern: ^[a-z0-9_]{2,80}$.  |
| `schema` | string |  | FollowTheMoney schema name: Person, Company, Organization, LegalEntity, PublicBody, Vessel, Airplane, Address, CryptoWallet, Security. Pattern: ^[A-Z][A-Za-z]{2,40}$.  |
| `topics` | array |  | FollowTheMoney topic codes, e.g. sanction, sanction.linked, role.pep, role.rca, poi, wanted, crime, debarment, export.control. Several values are combined with AND by the site (an entity must carry every listed topic),…  |
| `datasets` | array |  | Restrict to entities present in these dataset names (us_ofac_sdn, eu_fsf, wikidata, ...). Several values are combined with AND by the site (the entity must appear in every listed dataset), never OR.  |
| `countries` | array |  | Lower-case country codes as OpenSanctions uses them, including historic/territory codes (ru, ua, suhh, ua-cri, eu). Several values are combined with AND by the site (the entity must be linked to every listed country),…  |
| `program_id` | string |  | Sanctions program code (EU-UKR, US-IRAN, GB-RUS, ...); sent as filter=properties.programId:<id>. Pattern: ^[A-Z0-9][A-Z0-9-]{1,40}$.  |
| `continuation` | string |  | Value of next_continuation from a previous page (the site's offset). Pattern: ^[0-9]{1,6}$.  |

## Details

The OpenSanctions Search Entities API searches across global sanctions lists, politically exposed persons (PEPs), and watchlists. It accepts an optional free-text name query alongside structural filters such as countries, datasets, topics, entity schema, and program codes. Responses contain a paginated list of matching entities, aggregate facet counts, and pagination continuation tokens.

### Use cases

- Look up a target entity's unique identifier to fetch full profile details with the get_entity API.
- Screen counterparty names against specific sanction topics and export control lists.
- Filter entities by country codes and schema types to inspect exposure in specific jurisdictions.
- Browse all listed entities within a specific sanctions program without providing a name query.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/opensanctions/search-entities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "Vladimir Putin", "topics": ["sanction"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Value of next_continuation from a previous page (the site's offset). Pattern: ^[0-9]{1,6}$. |
| `countries` | array<string> | No | Lower-case country codes as OpenSanctions uses them, including historic/territory codes (ru, ua, suhh, ua-cri, eu). Several values are combined with AND by the site (the entity must be linked to every listed country), never OR. |
| `datasets` | array<string> | No | Restrict to entities present in these dataset names (us_ofac_sdn, eu_fsf, wikidata, ...). Several values are combined with AND by the site (the entity must appear in every listed dataset), never OR. |
| `program_id` | string | No | Sanctions program code (EU-UKR, US-IRAN, GB-RUS, ...); sent as filter=properties.programId:<id>. Pattern: ^[A-Z0-9][A-Z0-9-]{1,40}$. |
| `q` | string | No | Free-text name query. Optional when at least one filter is given. |
| `schema` | string | No | FollowTheMoney schema name: Person, Company, Organization, LegalEntity, PublicBody, Vessel, Airplane, Address, CryptoWallet, Security. Pattern: ^[A-Z][A-Za-z]{2,40}$. |
| `scope` | string | No | Dataset or collection to search within (default: the site's 'default' collection). Pattern: ^[a-z0-9_]{2,80}$. |
| `topics` | array<string> | No | FollowTheMoney topic codes, e.g. sanction, sanction.linked, role.pep, role.rca, poi, wanted, crime, debarment, export.control. Several values are combined with AND by the site (an entity must carry every listed topic), never OR: for any-of screening make one call per topic. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_equivalent_url": "https://api.opensanctions.org/search/default?q=Vladimir%20Putin&topics=sanction",
  "data_current_as_of": "2026-12-14T12:44:48",
  "facets": {
    "countries": [
      {
        "count": 344,
        "id": "ru",
        "label": "Russia"
      }
    ],
    "datasets": [
      {
        "count": 333,
        "id": "ru_acf_bribetakers",
        "label": "ACF List of War Enablers"
      }
    ],
    "topics": [
      {
        "count": 343,
        "id": "poi",
        "label": "Person of interest"
      }
    ]
  },
  "next_continuation": "25",
  "observed_at_ms": 1797263116981,
  "offset": 0,
  "page_size": 25,
  "results": [
    {
      "country_names": [
        "Russia"
      ],
      "entity_id": "Q7747",
      "name": "Vladimir Putin",
      "schema_label": "Person",
      "topic_labels": [
        "Export controlled"
      ],
      "url": "https://www.opensanctions.org/entities/Q7747/"
    }
  ],
  "source_url": "https://www.opensanctions.org/search/?q=Vladimir+Putin&topics=sanction",
  "total": 349
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | The total number of entities matching the search and filter criteria. |
| `offset` | The current item offset index for the returned page of results. |
| `page_size` | The number of entity records returned in the current page, which defaults to 25. |
| `next_continuation` | The continuation token to supply in the subsequent request to retrieve the next page. |
| `facets.countries[].id` | The lowercase country code identifying a matched jurisdiction facet. |
| `facets.countries[].count` | The aggregate number of matching records associated with the specified country code. |
| `results[].entity_id` | The unique identifier for the entity, usable with [opensanctions/get-entity](/apis/opensanctions/get-entity). |
| `results[].name` | The primary recorded display name of the entity. |
| `results[].schema_label` | The FollowTheMoney schema classification of the entity, such as Person or Company. |
| `results[].topic_labels` | Array of human-readable topic labels assigned to the entity, such as Sanctioned or PEP. |

### Notes

- The query parameter `q` is optional if at least one filter (such as `topics`, `countries`, or `program_id`) is specified.
- Array filter parameters (`countries`, `datasets`, and `topics`) are joined using AND logic; entities must match every specified element rather than any single one.
- Paginate through results by passing the string value from `next_continuation` into the `continuation` parameter of the next request.
- Use the returned `results[].entity_id` values to retrieve full profiles and property graphs via [opensanctions/get-entity](/apis/opensanctions/get-entity).
- Data comes from OpenSanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/opensanctions/search-entities.json`](../../../catalog/models/opensanctions/search-entities.json) · Store page: https://www.sandbase.ai/model/opensanctions/search-entities
