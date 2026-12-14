# OFAC Sanctions Search API: pricing, parameters and code examples

`ofac/search` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program / country / type, and get entity ids for `record` or `entity`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ofac/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | City.  |
| `list` | string |  | List.  |
| `name` | string |  | Name (fuzzy, scored against the min_score threshold). A digital currency address typed here is screened as `id_number` (the name search never matches wallets).  |
| `type` | string |  | Type.  |
| `state` | string |  | State or province; U.S. states as the two-letter USPS abbreviation (the site's own rule).  |
| `country` | string |  | Country name exactly as the form's country list spells it (Cuba, Russia, Korea, North ...).  |
| `programs` | array |  | Program codes as the form lists them (CUBA, RUSSIA-EO14024, UKRAINE-EO13662 ...; see `reference_lists`). Unknown codes fail with invalid_input.  |
| `id_number` | string |  | ID number or digital currency address (passport, tax id, registration number, wallet address ...), exact and case-insensitive.  |
| `min_score` | number |  | Minimum name match score (the slider); 100 returns exact-ish matches only.  |
| `address_param` | string |  | Street address line (the site's Address box). A digital currency address typed here is screened as `id_number`: the Address box never matches wallets, so the call would otherwise return a false `total: 0`.  |

## Details

This API searches the official OFAC SDN and Non-SDN sanctions lists in a single request and returns all matching records. It accepts screening criteria such as entity or individual names, identification numbers, digital currency wallet addresses, locations, and specific sanctions programs. Matches include standardized OFAC entity identifiers, match scores, program affiliations, and source update timestamps.

### Use cases

- Screen customer or vendor names against OFAC sanctions during automated onboarding workflows.
- Check crypto wallet addresses or government-issued ID numbers against SDN listings with exact matching.
- Filter and export all active sanctions targets associated with a specific sanctions program or jurisdiction.
- Retrieve OFAC entity IDs to fetch expanded profile details from related entity lookup endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "GAZPROM"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | No | Street address line (the site's Address box). A digital currency address typed here is screened as `id_number`: the Address box never matches wallets, so the call would otherwise return a false `total: 0`. |
| `city` | string | No | City. |
| `country` | string | No | Country name exactly as the form's country list spells it (Cuba, Russia, Korea, North ...). |
| `id_number` | string | No | ID number or digital currency address (passport, tax id, registration number, wallet address ...), exact and case-insensitive. |
| `list` | string | No | List. |
| `min_score` | number | No | Minimum name match score (the slider); 100 returns exact-ish matches only. |
| `name` | string | No | Name (fuzzy, scored against the min_score threshold). A digital currency address typed here is screened as `id_number` (the name search never matches wallets). |
| `programs` | array<string> | No | Program codes as the form lists them (CUBA, RUSSIA-EO14024, UKRAINE-EO13662 ...; see `reference_lists`). Unknown codes fail with invalid_input. |
| `state` | string | No | State or province; U.S. states as the two-letter USPS abbreviation (the site's own rule). |
| `type` | string | No | Type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "non_sdn_list_updated": "11/4/2026 12:33:06 PM",
  "observed_at_ms": 1797263115742,
  "query": {
    "min_score": 100,
    "name": "GAZPROM"
  },
  "results": [
    {
      "address": "d. 6 ul. Nametkina",
      "detail_url": "https://sanctionssearch.ofac.treas.gov/Details.aspx?id=19686",
      "entity_id": 19686,
      "list": "Non-SDN",
      "name": "AKTSIONERNOE OBSHCHESTVO 'GAZPROM PROMGAZ'",
      "programs": [
        "UKRAINE-EO13662"
      ],
      "score": 100,
      "type": "Entity"
    }
  ],
  "sdn_list_updated": "12/10/2026 10:01:51 AM",
  "source_url": "https://sanctionssearch.ofac.treas.gov/",
  "total": 170
}
```

### Response fields

| Field | Meaning |
|---|---|
| `non_sdn_list_updated` | The date and time the source Non-SDN list was last modified, formatted as M/D/YYYY H:MM:SS AM/PM. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the query was executed against the source. |
| `query.min_score` | The minimum fuzzy match threshold score applied to the name search. |
| `query.name` | The raw name string submitted for fuzzy screening. |
| `results[].entity_id` | The unique numeric identifier assigned to the sanctions record by OFAC. |
| `results[].list` | The specific OFAC list the entry belongs to, such as SDN or Non-SDN. |
| `results[].name` | The full legal name or primary designation of the sanctioned entity or individual. |
| `results[].programs[]` | Sanctions program codes associated with the entity, such as UKRAINE-EO13662 or RUSSIA-EO14024. |
| `results[].score` | The fuzzy match confidence score for the name match, ranging up to 100. |
| `total` | The total number of sanction records matching the query parameters. |

### Notes

- The endpoint returns all matching rows at once without pagination, and searches yielding no matches return a successful response with total set to 0.
- Only name uses fuzzy matching evaluated against min_score; id_number matches are exact, case-insensitive, and do not return a score.
- Digital currency addresses passed in name or address are automatically rerouted and screened as id_number values to prevent false negatives.
- Entity identifiers from results[].entity_id can be passed directly to [ofac/entity](/apis/ofac/entity) or [ofac/record](/apis/ofac/record) to inspect full entry details.
- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/search.json`](../../../catalog/models/ofac/search.json) · Store page: https://www.sandbase.ai/model/ofac/search
