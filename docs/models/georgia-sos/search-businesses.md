# Georgia Corporations Search Businesses API: pricing, parameters and code examples

`georgia-sos/search-businesses` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find an entity's business_id and control number; use `get_business` for the full record.

## Pricing

- **$0.01 per call** (USD)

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

Search the Georgia business registry (POST /BusinessSearch) by business name, control number, registered agent name, officer (principal) name or designated agent name, with the site's Contains / StartsWith / ExactMatch criteria. Returns the results grid as displayed: business name, control number, business type, principal office address, registered or designated agent name, status, and the site's internal numeric business_id that `get_business`, `get_filing_history` and `get_name_history` take. A former name that matches the query is listed as its own row carrying the entity's business_id and control number with null business_type, address, agent and status; the current-name row with the same business_id carries them. 25 rows per page. The site's StartsWith is a normalised word match rather than a strict prefix (`Delta` also finds `Bold Delta Kappa Foundation`); Contains is the broadest. Page 1 carries the true totals; on later pages the site's pager is unreliable for a stateless request, so total_pages and total_records are null there and the continuation is derived from a full 25-row page. A search with no match is a valid empty result (the site's 'No data found.'), not an error. Broad searches (a common agent name) can take 30 s or more upstream.

### When to use

Start here to find an entity's business_id and control number; use `get_business` for the full record.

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

### Notes

- Data comes from Georgia Corporations through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-businesses.json`](../../../catalog/models/georgia-sos/search-businesses.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-businesses
