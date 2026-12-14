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

Sanctions List Search: one WebForms postback (GET the form for its __VIEWSTATE, POST the criteria) returning every matching row of the SDN and Non-SDN lists at once (the site has no pager). Only `name` is fuzzy; `min_score` (default 100) is the minimum match score for name matches; `id_number` matches ID numbers and digital currency addresses exactly and rows then carry no score. A digital currency address given as `name` or `address` is screened as `id_number` too (the Name and Address boxes never match wallets), and `query` echoes the criteria as sent. `programs`, `country`, `type` and `list` must be values the form offers (the function validates them against the live option lists and fails with invalid_input otherwise). Each row carries the OFAC entity id shared with `record` and `entity`. A search that matches nothing is a successful empty result (total 0).

### When to use

Screen a name, ID number, digital currency address or address against OFAC's lists, or list the records of a program / country / type, and get entity ids for `record` or `entity`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "non_sdn_list_updated": "9/14/2026 2:35:42 PM",
  "observed_at_ms": 1791163786484,
  "query": {
    "id_number": "7736050003",
    "min_score": 100
  },
  "results": [
    {
      "address": "2/3 Lakhtinsky Avenue; Bldg. 1",
      "detail_url": "https://sanctionssearch.ofac.treas.gov/Details.aspx?id=17250",
      "entity_id": 17250,
      "list": "Non-SDN",
      "name": "PUBLIC JOINT STOCK COMPANY GAZPROM",
      "programs": [
        "RUSSIA-EO14024"
      ],
      "score": null,
      "type": "Entity"
    }
  ],
  "sdn_list_updated": "10/2/2026 11:55:41 AM",
  "source_url": "https://sanctionssearch.ofac.treas.gov/",
  "total": 1
}
```

### Notes

- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/search.json`](../../../catalog/models/ofac/search.json) · Store page: https://www.sandbase.ai/model/ofac/search
