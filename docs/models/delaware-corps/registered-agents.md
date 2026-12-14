# Delaware Corporations Registered Agents API: pricing, parameters and code examples

`delaware-corps/registered-agents` · data API · Delaware Division of Corporations · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need the contact details of a Delaware registered agent named on an entity record, or the full list of agents the Division posts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "delaware-corps/registered-agents"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('delaware-corps/registered-agents', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("delaware-corps/registered-agents", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "delaware-corps/registered-agents", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/delaware-corps/registered-agents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Optional case-insensitive substring to match against the agent name. Omit for the whole list.  |

## Details

This API returns the Delaware Division of Corporations' directory of registered agents, including business names, physical addresses, and direct contact details. It accepts an optional substring filter to search for specific agent names, or returns the full directory when omitted.

### Use cases

- Looking up service-of-process contact details for an agent identified in a Delaware entity filing.
- Validating and normalizing registered agent mailing addresses across Delaware company portfolios.
- Selecting an active registered agent for new Delaware business incorporations.
- Auditing registered agent market share and geographic distribution within Delaware counties.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/delaware-corps/registered-agents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | No | Optional case-insensitive substring to match against the agent name. Omit for the whole list. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agents": [
    {
      "address_lines": [
        "8 The Green, Suite E"
      ],
      "city": "Dover",
      "county": null,
      "email": "agent@abestregisteredagent.com",
      "fax": null,
      "name": "A Best Registered Agent LLC",
      "phone": "(302) 546-5526",
      "postal_code": "19901",
      "state": "DE",
      "website": "https://www.abestregisteredagent.com/"
    }
  ],
  "count": 112,
  "observed_at_ms": 1797196893630,
  "query": null,
  "source": "https://corp.delaware.gov/agents/",
  "total": 112
}
```

### Response fields

| Field | Meaning |
|---|---|
| `agents[].name` | The official legal name of the registered agent entity or individual. |
| `agents[].address_lines[]` | Street address lines for the registered agent's physical office location. |
| `agents[].city` | The Delaware city where the registered agent is located. |
| `agents[].county` | The Delaware county where the registered agent is situated, or null if not provided. |
| `agents[].postal_code` | The 5-digit ZIP code for the registered agent address. |
| `agents[].phone` | The primary telephone number for contacting the registered agent. |
| `agents[].email` | The registered agent's public contact email address, or null if unavailable. |
| `agents[].website` | The official website URL for the registered agent, or null if unavailable. |
| `count` | The number of agent records returned in the current response matching the query. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the source directory was accessed. |

### Notes

- Provide an empty request body `{}` to retrieve the complete directory of approximately 110 registered agents.
- The `query` parameter performs a case-insensitive substring match against `agents[].name`.
- Fields such as `county`, `email`, `fax`, and `website` return `null` if omitted by the Division of Corporations.
- To find an entity's assigned agent name before looking up contact details here, use [delaware-corps/entity](/apis/delaware-corps/entity) or search by company name using [delaware-corps/search](/apis/delaware-corps/search).
- Data comes from Delaware Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/delaware-corps/registered-agents.json`](../../../catalog/models/delaware-corps/registered-agents.json) · Store page: https://www.sandbase.ai/model/delaware-corps/registered-agents
