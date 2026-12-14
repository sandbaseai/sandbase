# Greenhouse Offices API: pricing, parameters and code examples

`greenhouse/offices` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To discover office ids for search or to see where an employer is hiring.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The offices of an employer's Greenhouse board from the public Job Board API (GET /v1/boards/<token>/offices): id, name, location, hierarchy and the number of open posts per office and per department within it.

### When to use

To discover office ids for search or to see where an employer is hiring.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "count": 11,
  "observed_at_ms": 1789866032954,
  "offices": [
    {
      "child_ids": [],
      "departments": [],
      "id": 4120568002,
      "job_count": 0,
      "location": null,
      "name": "Canada",
      "parent_id": null
    }
  ],
  "source": "greenhouse.io",
  "source_url": "https://boards-api.greenhouse.io/v1/boards/discord/offices"
}
```

### Notes

- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/offices.json`](../../../catalog/models/greenhouse/offices.json) · Store page: https://www.sandbase.ai/model/greenhouse/offices
