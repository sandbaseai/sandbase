# Greenhouse Board API: pricing, parameters and code examples

`greenhouse/board` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To confirm a board token exists on Greenhouse and read the employer's name and blurb before listing its openings with jobs or search.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/board"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('greenhouse/board', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("greenhouse/board", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "greenhouse/board", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/greenhouse/board` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Greenhouse board URL on job-boards.greenhouse.io, boards.greenhouse.io (including /embed/job_board?for=<token>) or boards-api.greenhouse.io/v1/boards/<token>; the .eu.greenhouse.io variants of those hosts…  |
| `board_token` | string |  | The employer's Greenhouse board token: the slug in https://job-boards.greenhouse.io/<board_token> or boards.greenhouse.io/embed/job_board?for=<board_token> (e.g. discord, gitlab). Case-insensitive. Pattern:…  |

## Details

Describe an employer's Greenhouse job board: its name and the employer's introduction text, from the public Job Board API (GET /v1/boards/<token>).

### When to use

To confirm a board token exists on Greenhouse and read the employer's name and blurb before listing its openings with jobs or search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/board" \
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
      "alexandriaId": "fb4513b33f67ef9e75efe5a65d8c0a24639e735435d811c513481d709f6dcdce",
      "capability": "jobs/board",
      "error": {
        "code": "missing_option",
        "message": "jobs/board requires one of board_token or url.",
        "status": 400
      },
      "feedbackRef": "aBhbVA2wi-4",
      "feedbackToken": "v1.WyJmYjQ1MTNiMzNmNjdlZjllNzVlZmU1YTY1ZDhjMGEyNDYzOWU3MzU0MzVkODExYzUxMzQ4MWQ3MDlmNmRjZGNlIiwiZ3JlZW5ob3VzZS1pbyIsImpvYnMvYm9hcmQiLDE3OTcxNTA1ODld.G8HxN9RSM...",
      "provider": "greenhouse-io"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Greenhouse through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/board.json`](../../../catalog/models/greenhouse/board.json) · Store page: https://www.sandbase.ai/model/greenhouse/board
