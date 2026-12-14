# Companies House Name Availability API: pricing, parameters and code examples

`companies-house/name-availability` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read the source name-conflict check.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/name-availability", "name": "SANDBASE TEST LTD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/name-availability', {'name': 'SANDBASE TEST LTD'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/name-availability", {
  "name": "SANDBASE TEST LTD"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/name-availability", sandbase.Params{
	"name": "SANDBASE TEST LTD",
})
```

Same call via the path form: `POST /v1/api/companies-house/name-availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Name.  |

## Details

The Companies House Name Availability API checks whether a proposed company name has an exact match on the UK register. It accepts a single company name string as input and returns match counts, matching records, and conflict outcome flags. The check indicates whether an identical match exists, but an absence of matches does not guarantee successful incorporation.

### Use cases

- Screening candidate business names during pre-incorporation workflows.
- Validating proposed entity names within automated company formation software.
- Checking brand and subsidiary names for direct conflicts against existing registered entities.
- Pre-filtering business registration requests in accounting and legal onboarding forms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/name-availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "SANDBASE TEST LTD"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "message": "No exact company name matches found for \"SANDBASE TEST LTD\"",
  "observed_at_ms": 1797128930669,
  "outcome": "no_exact_match",
  "query": "SANDBASE TEST LTD",
  "records": [],
  "registration_guaranteed": false,
  "returned": 0,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company-name-availability?q=SANDBASE+TEST+LTD",
  "state": "empty"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `message` | Human-readable summary of the name availability query result. |
| `observed_at_ms` | Unix timestamp in milliseconds when the availability check was executed. |
| `outcome` | Status string of the lookup result, such as 'no_exact_match'. |
| `query` | The submitted company name string that was evaluated. |
| `records` | Array of conflicting company records identified during the check. |
| `registration_guaranteed` | Boolean indicating whether the name is guaranteed to be registerable. |
| `returned` | Integer count of matched records returned in the records array. |
| `source_url` | Direct URL to the Companies House web interface for this name search. |
| `state` | Result status indicator, such as 'empty' when no conflicting records exist. |

### Notes

- Requests require a JSON body containing the `name` string to check.
- Even when `records` is empty and `outcome` is 'no_exact_match', `registration_guaranteed` remains false because broader rules like sensitive words or similarity checks may still prevent registration.
- To look up details on registered entities or perform partial string queries, use [companies-house/search](/apis/companies-house/search) or [companies-house/advanced-search](/apis/companies-house/advanced-search).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/name-availability.json`](../../../catalog/models/companies-house/name-availability.json) · Store page: https://www.sandbase.ai/model/companies-house/name-availability
