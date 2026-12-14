# Georgia Corporations Search Businesses API: pricing, parameters and code examples

`georgia-sos/search-businesses` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find an entity's business_id and control number; use `get_business` for the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/search-businesses", "query": "H853425"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/search-businesses', {'query': 'H853425'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("georgia-sos/search-businesses", {
  "query": "H853425"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "georgia-sos/search-businesses", sandbase.Params{
	"query": "H853425",
})
```

Same call via the path form: `POST /v1/api/georgia-sos/search-businesses` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based results page, 25 rows per page. Pages after the first re-return the criteria with the site's pidx parameter.  |
| `match` | string |  | The site's SearchCriteria: Contains (default), StartsWith (a normalised word match, not a strict prefix) or ExactMatch.  |
| `query` | string | yes | Search text: a business name fragment, a control number (e.g. `H853425`, `0453350`, `21282188`), an agent name or an officer name, depending on search_type.  |
| `search_type` | string |  | Which field the site searches: BusinessName, ControlNo, AgentName (registered agent), PrincipalName (officer) or DesignatedAgentName.  |

## Details

Searches the Georgia Secretary of State business registry by entity name, control number, officer name, or agent name. It returns a paginated list of matching business records with their control numbers, status, and internal business identifiers. The API requires a query string and supports configurable search fields and matching modes.

### Use cases

- Locating an entity's internal business ID and control number to prepare for detailed record lookups.
- Checking whether a Georgia company is active or dissolved prior to onboarding.
- Finding all registered entities associated with a specific principal officer or registered agent.
- Identifying companies by historic or former names returned in search results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/search-businesses" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "H853425"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `match` | string | No | The site's SearchCriteria: Contains (default), StartsWith (a normalised word match, not a strict prefix) or ExactMatch. |
| `page` | number | No | 1-based results page, 25 rows per page. Pages after the first re-return the criteria with the site's pidx parameter. |
| `query` | string | Yes | Search text: a business name fragment, a control number (e.g. `H853425`, `0453350`, `21282188`), an agent name or an officer name, depending on search_type. |
| `search_type` | string | No | Which field the site searches: BusinessName, ControlNo, AgentName (registered agent), PrincipalName (officer) or DesignatedAgentName. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "match": "contains",
  "observed_at_ms": 1797167797560,
  "page": 1,
  "query": "H853425",
  "results": [],
  "search_type": "business_name",
  "source_url": "https://ecorp.sos.ga.gov/BusinessSearch",
  "total_pages": 0,
  "total_records": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `match` | The matching rule applied to the query, such as contains, startswith, or exactmatch. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds recording when the registry lookup was completed. |
| `page` | The current 1-based page number of the results. |
| `query` | The search term submitted in the request. |
| `results` | List of matching business records returned for the query. |
| `search_type` | The registry field targeted by the search, such as business_name or control_no. |
| `source_url` | The Georgia Secretary of State registry URL queried. |
| `total_pages` | Total count of result pages available, populated on page 1 and null on subsequent pages. |
| `total_records` | Total number of entities matching the search criteria, populated on page 1 and null on subsequent pages. |

### Notes

- Pass the retrieved business_id to [georgia-sos/get-business](/apis/georgia-sos/get-business) or [georgia-sos/get-filing-history](/apis/georgia-sos/get-filing-history) for complete profile and document records.
- Results return up to 25 rows per page; total_records and total_pages are calculated on page 1 only and return null on page 2 and higher.
- When no entities match the criteria, the endpoint returns an empty results array with total_records set to 0 instead of an error.
- The startswith match mode performs a normalized word-level match rather than a strict character-level prefix check.
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-businesses.json`](../../../catalog/models/georgia-sos/search-businesses.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-businesses
