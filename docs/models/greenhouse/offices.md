# Greenhouse Offices API: pricing, parameters and code examples

`greenhouse/offices` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To discover office ids for search or to see where an employer is hiring.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/offices"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/offices', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/offices", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/offices", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/offices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

This API retrieves office location data and hierarchy from an employer's Greenhouse job board, including open job counts per office and department. It requires either a Greenhouse board token or a direct job board URL to identify the employer.

### Use cases

- Discover office IDs to filter job queries in search endpoints.
- Map the physical and remote office locations where an employer is actively hiring.
- Monitor headcount growth by analyzing open role counts across regional offices.
- Inspect hierarchical relationships between corporate headquarters and branch offices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/offices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board_token` | string | No | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$. |
| `url` | string | No | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts (EU-hosted boards) are accepted too. Exactly one of board_token or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "307e0b8ef7c5dc857ab9857af1737a5df2d92db1339d5b8874b303f5885ec7c1",
      "capability": "jobs/offices",
      "error": {
        "code": "missing_option",
        "message": "jobs/offices requires one of board_token or url.",
        "status": 400
      },
      "feedbackRef": "azGbNGGV9zv",
      "feedbackToken": "v1.WyIzMDdlMGI4ZWY3YzVkYzg1N2FiOTg1N2FmMTczN2E1ZGYyZDkyZGIxMzM5ZDViODg3NGIzMDNmNTg4NWVjN2MxIiwiZ3JlZW5ob3VzZS1pbyIsImpvYnMvb2ZmaWNlcyIsMTc5NzE1MDU5MF0.ehaJj6...",
      "provider": "greenhouse-io"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array of result objects returned for the query operation. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal execution identifier for the request. |
| `alexandria[].capability` | The specific integration capability invoked, returning 'jobs/offices'. |
| `alexandria[].error.code` | Machine-readable error category string when a request fails validation. |
| `alexandria[].error.message` | Human-readable explanation of why the request could not be processed. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].provider` | Service identifier representing the target job board platform, set to 'greenhouse-io'. |

### Notes

- You must pass exactly one identifier: either 'board_token' (a slug matching ^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$) or a full 'url'.
- Supported URL formats include job-boards.greenhouse.io, boards.greenhouse.io, boards-api.greenhouse.io, and their .eu.greenhouse.io equivalents.
- Use office identifiers returned by this endpoint to filter job listings in [greenhouse/jobs](/apis/greenhouse/jobs) and [greenhouse/search](/apis/greenhouse/search).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/offices.json`](../../../catalog/models/greenhouse/offices.json) · Store page: https://www.sandbase.ai/model/greenhouse/offices
