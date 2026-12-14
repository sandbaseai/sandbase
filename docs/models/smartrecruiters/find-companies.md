# SmartRecruiters Find Companies API: pricing, parameters and code examples

`smartrecruiters/find-companies` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When you know an employer's name but not its SmartRecruiters identifier.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/find-companies", "query": "bosch"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('smartrecruiters/find-companies', {'query': 'bosch'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("smartrecruiters/find-companies", {
  "query": "bosch"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "smartrecruiters/find-companies", sandbase.Params{
	"query": "bosch",
})
```

Same call via the path form: `POST /v1/api/smartrecruiters/find-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Company name or part of it.  |

## Details

The SmartRecruiters Find Companies API searches for organizations registered on SmartRecruiters by name. It accepts a partial or full company name as a query string and returns up to 100 matching company profiles with their SmartRecruiters identifiers. Use this to obtain the employer identifier required by downstream company job endpoints.

### Use cases

- Find an employer's identifier using a plain-text corporate name.
- Resolve subsidiary or regional employer names to their specific SmartRecruiters careers portal handles.
- Validate whether a target hiring company hosts their public job board on SmartRecruiters.
- Retrieve the direct SmartRecruiters careers page URL for a designated employer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/find-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bosch"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Company name or part of it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 4,
  "items": [
    {
      "careers_url": "https://jobs.smartrecruiters.com/BoschGroup",
      "identifier": "BoschGroup",
      "name": "Bosch Group"
    }
  ],
  "observed_at_ms": 1797150614256,
  "query": "bosch",
  "source": "smartrecruiters.com"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of company matches returned for the search query. |
| `items` | An array containing matching company records, up to 100 entries. |
| `items[].careers_url` | The full HTTPS URL pointing to the employer's public SmartRecruiters careers page. |
| `items[].identifier` | The unique company identifier token used across SmartRecruiters endpoints. |
| `items[].name` | The official display name of the employer. |
| `observed_at_ms` | The timestamp indicating when the search was executed, in Unix epoch milliseconds. |
| `query` | The raw search text string passed into the request parameter. |
| `source` | The domain name that provided the search results. |

### Notes

- The input query parameter accepts full or partial company names and returns up to 100 matching items.
- Pass the retrieved items[].identifier to [smartrecruiters/list-company-jobs](/apis/smartrecruiters/list-company-jobs) to fetch current job openings for that employer.
- If no companies match the submitted query string, the API returns a count of 0 with an empty items array.
- Data comes from SmartRecruiters and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/find-companies.json`](../../../catalog/models/smartrecruiters/find-companies.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/find-companies
