# Delaware Corporations Registered Agents API: pricing, parameters and code examples

`delaware-corps/registered-agents` · data API · Delaware Division of Corporations · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You need the contact details of a Delaware registered agent named on an entity record, or the full list of agents the Division posts.

## Pricing

- **$0.01 per call** (USD)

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

The Delaware Division of Corporations' list of registered agents (corp.delaware.gov/agents/, one static page, about 110 agents): name, street address lines, city, state, postal code, county, phone, fax, email and website as the Division posts them. Optional case-insensitive substring filter on the agent name.

### When to use

You need the contact details of a Delaware registered agent named on an entity record, or the full list of agents the Division posts.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agents": [
    {
      "address_lines": [
        "850 New Burton Road, Suite 201"
      ],
      "city": "Dover",
      "county": "Kent County",
      "email": "delaware.orders@cogencyglobal.com",
      "fax": "(800)253-5177",
      "name": "Cogency Global Inc.",
      "phone": "(800)483-1140",
      "postal_code": "19904",
      "state": "DE",
      "website": "http://www.cogencyglobal.com"
    }
  ],
  "count": 1,
  "observed_at_ms": 1790283785750,
  "query": "cogency",
  "source": "https://corp.delaware.gov/agents/",
  "total": 112
}
```

### Notes

- Data comes from Delaware Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/delaware-corps/registered-agents.json`](../../../catalog/models/delaware-corps/registered-agents.json) · Store page: https://www.sandbase.ai/model/delaware-corps/registered-agents
