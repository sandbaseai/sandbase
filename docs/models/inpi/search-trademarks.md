# INPI Search Trademarks API: pricing, parameters and code examples

`inpi/search-trademarks` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find trademarks by name, owner or Nice class, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/search-trademarks"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/search-trademarks', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/search-trademarks", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/search-trademarks", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/inpi/search-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Full-text query over mark name, applicants and representatives (the site's search box). Give `q` or `mark_name`.  |
| `page` | number |  | 1-based page; page * per_page must stay within the source's 10000-hit window.  |
| `sort` | string |  | Sort.  |
| `order` | string |  | Sort direction; defaults to desc for date sorts and asc otherwise.  |
| `offices` | array |  | Restrict to offices; default all three.  |
| `per_page` | number |  | Hits per page (the site's own choices are 20, 50, 100).  |
| `statuses` | array |  | markCurrentStatusCode values exactly as the office labels them (e.g. 'Marque enregistrée', 'Registered').  |
| `mark_name` | string |  | Mark-name-only match (advanced search 'Nom de la marque'). Give `q` or `mark_name`.  |
| `nice_classes` | array |  | Nice classes 1-45; each is sent in every spelling the offices use (3, 03, 003).  |
| `mark_features` | array |  | markFeature values (Word, Figurative, 3-D, Sound, ...).  |

## Details

This API searches trademark records with legal effect in France, covering French national marks (INPI), European Union trademarks (EUIPO), and international registrations (WIPO). Searches require either the full-text search string `q` or the specific `mark_name` parameter. Results include matching mark summaries and identifiers that can be queried in full detail using the trademark retrieval endpoint.

### Use cases

- Screen brand names across French, EU, and international trademark registers within specific Nice classification classes.
- Track trademark applications and registered portfolios associated with specific competitors or legal representatives.
- Verify the current legal status and registration feature types for existing marks prior to filing.
- Obtain mark identifiers to retrieve complete legal histories and status documents from inpi/get-trademarks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mark_features` | array<string> | No | markFeature values (Word, Figurative, 3-D, Sound, ...). |
| `mark_name` | string | No | Mark-name-only match (advanced search 'Nom de la marque'). Give `q` or `mark_name`. |
| `nice_classes` | array<string> | No | Nice classes 1-45; each is sent in every spelling the offices use (3, 03, 003). |
| `offices` | array<string> | No | Restrict to offices; default all three. |
| `order` | string | No | Sort direction; defaults to desc for date sorts and asc otherwise. |
| `page` | number | No | 1-based page; page * per_page must stay within the source's 10000-hit window. |
| `per_page` | number | No | Hits per page (the site's own choices are 20, 50, 100). |
| `q` | string | No | Full-text query over mark name, applicants and representatives (the site's search box). Give `q` or `mark_name`. |
| `sort` | string | No | Sort. |
| `statuses` | array<string> | No | markCurrentStatusCode values exactly as the office labels them (e.g. 'Marque enregistrée', 'Registered'). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "c3bbb7f658a606ef431ab237f37ff054ca725ece90bc3e85d0b55dfee3f19a1e",
      "capability": "intellectual-property-registers/search_trademarks",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: q: one of `q` or `mark_name` is required",
        "status": 400
      },
      "feedbackRef": "aAJs0CIvadF",
      "feedbackToken": "v1.WyJjM2JiYjdmNjU4YTYwNmVmNDMxYWIyMzdmMzdmZjA1NGNhNzI1ZWNlOTBiYzNlODVkMGI1NWRmZWUzZjE5YTFlIiwiZGF0YS1pbnBpLWZyIiwiaW50ZWxsZWN0dWFsLXByb3BlcnR5LXJlZ2lzdGVycy...",
      "provider": "data-inpi-fr",
      "providerRequestId": "1e77141d-ec96-448f-958c-2c9753eba59b",
      "workflowRunId": "1e77141d-ec96-448f-958c-2c9753eba59b"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier assigned to the specific execution item. |
| `alexandria[].capability` | Name of the capability executed for the request. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request was rejected. |
| `alexandria[].error.message` | Human-readable explanation of input validation failures or workflow rejections. |
| `alexandria[].error.status` | HTTP status code integer associated with the error response. |
| `alexandria[].provider` | Identifier code of the data system that handled the query. |
| `alexandria[].workflowRunId` | UUID identifying the specific backend run sequence for the query. |

### Notes

- At least one of `q` or `mark_name` must be provided in the request body, or a 400 validation error will be returned.
- Pagination is 1-based via `page` and `per_page` (accepted sizes are typically 20, 50, or 100), and `page * per_page` cannot exceed 10,000 total hits.
- Returned mark identifiers can be passed to [inpi/get-trademarks](/apis/inpi/get-trademarks) to retrieve complete filing dossiers and representative details.
- Data comes from INPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/search-trademarks.json`](../../../catalog/models/inpi/search-trademarks.json) · Store page: https://www.sandbase.ai/model/inpi/search-trademarks
