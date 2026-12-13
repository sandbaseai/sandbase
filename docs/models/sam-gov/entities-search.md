# SAM.gov Entities Search API: pricing, parameters and code examples

`sam-gov/entities-search` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find registrants by name, NAICS or state; use entities_get when you already have a UEI or CAGE.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/entities-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/entities-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/entities-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/entities-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/entities-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | Physical-address city.  |
| `page` | number |  | 0-based page (default 0); page * size may not exceed 10,000.  |
| `size` | number |  | Records per page, 1 to 10 (SAM.gov's hard limit; default 10).  |
| `state` | string |  | Physical-address state or province code (VA, CA ...). Pattern: ^[A-Za-z]{2}$.  |
| `uei_sam` | string |  | Twelve-character Unique Entity ID. Pattern: ^[A-Za-z0-9]{12}$.  |
| `cage_code` | string |  | Five-character CAGE code. Pattern: ^[A-Za-z0-9]{5}$.  |
| `naics_code` | string |  | Any NAICS code on the registration. Pattern: ^[0-9]{6}$.  |
| `primary_naics` | string |  | Six-digit primary NAICS code. Pattern: ^[0-9]{6}$.  |
| `legal_business_name` | string |  | Legal business name (SAM.gov matches on the name text).  |
| `registration_status` | string |  | A (active, default) or E (expired).  |

## Details

Search SAM.gov entity registrations (the public Entity Management API served keyless from sam.gov) by legal business name, primary or any NAICS code, physical-address state or city, CAGE or UEI, for active (default) or expired registrations. Each record carries UEI, CAGE, legal and DBA name, registration status and dates, exclusion flag, physical and mailing address, entity structure, state of incorporation, business types, primary NAICS and NAICS list, and the government and electronic business points of contact (name, title, address; the public tier has no email or phone). Pages of at most 10; SAM.gov serves at most 10,000 records per query.

### When to use

Find registrants by name, NAICS or state; use entities_get when you already have a UEI or CAGE.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/entities-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cage_code` | string | No | Five-character CAGE code. Pattern: ^[A-Za-z0-9]{5}$. |
| `city` | string | No | Physical-address city. |
| `legal_business_name` | string | No | Legal business name (SAM.gov matches on the name text). |
| `naics_code` | string | No | Any NAICS code on the registration. Pattern: ^[0-9]{6}$. |
| `page` | number | No | 0-based page (default 0); page * size may not exceed 10,000. |
| `primary_naics` | string | No | Six-digit primary NAICS code. Pattern: ^[0-9]{6}$. |
| `registration_status` | string | No | A (active, default) or E (expired). |
| `size` | number | No | Records per page, 1 to 10 (SAM.gov's hard limit; default 10). |
| `state` | string | No | Physical-address state or province code (VA, CA ...). Pattern: ^[A-Za-z]{2}$. |
| `uei_sam` | string | No | Twelve-character Unique Entity ID. Pattern: ^[A-Za-z0-9]{12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "decb3e057a1bdad7814cb4a6dfd24762e2ad372dd9500ba6e17f87c5552b713d",
      "capability": "opportunities/entities_search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give at least one filter: legal_business_name, primary_naics, naics_code, state, city, cage_code or uei_sam",
        "status": 400
      },
      "feedbackRef": "aa2puOHBLD1",
      "feedbackToken": "v1.WyJkZWNiM2UwNTdhMWJkYWQ3ODE0Y2I0YTZkZmQyNDc2MmUyYWQzNzJkZDk1MDBiYTZlMTdmODdjNTU1MmI3MTNkIiwic2FtLWdvdiIsIm9wcG9ydHVuaXRpZXMvZW50aXRpZXNfc2VhcmNoIiwxNzk3MT...",
      "provider": "sam-gov",
      "providerRequestId": "9b2719a1-65a7-4651-99d2-2f32520bffa2",
      "workflowRunId": "9b2719a1-65a7-4651-99d2-2f32520bffa2"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/entities-search.json`](../../../catalog/models/sam-gov/entities-search.json) · Store page: https://www.sandbase.ai/model/sam-gov/entities-search
