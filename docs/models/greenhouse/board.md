# Greenhouse Board API: pricing, parameters and code examples

`greenhouse/board` · data API · Greenhouse · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To confirm a board token exists on Greenhouse and read the employer's name and blurb before listing its openings with jobs or search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Greenhouse Board API returns basic metadata and introductory copy for an employer's public Greenhouse job board. It requires either a company board token slug or a full Greenhouse board URL to identify the organization.

### Use cases

- Verify that an employer board token is active and valid before running job listings queries.
- Display a company's introductory blurb and official name on an employer profile page.
- Resolve a pasted Greenhouse career page URL into its canonical board token and standard job board URL.
- Check when a company's public job board metadata was last fetched.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/greenhouse/board" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board_token": "discord"}'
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
  "board_token": "discord",
  "board_url": "https://job-boards.greenhouse.io/discord",
  "description_html": "<p><a href=\"https://discord.com/\">Discord</a> is a voice, video and text platform that helps friends come together to hang out, play games and have fun. When...",
  "description_text": "Discord is a voice, video and text platform that helps friends come together to hang out, play games and have fun. When Jason Citron and Stanislav Vishnevski...",
  "name": "Discord",
  "observed_at_ms": 1797262232041,
  "source": "greenhouse.io",
  "source_url": "https://boards-api.greenhouse.io/v1/boards/discord"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `board_token` | The unique identifier slug for the employer on Greenhouse. |
| `board_url` | The public web address of the employer's hosted job board. |
| `description_html` | The employer's introductory summary formatted with HTML markup. |
| `description_text` | The employer's introductory summary stripped of HTML formatting as plain text. |
| `name` | The official display name of the employer. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when this board information was retrieved. |
| `source` | The domain name of the platform hosting the board data. |
| `source_url` | The direct public API endpoint used to query this board's information. |

### Notes

- Requests must supply exactly one of `board_token` (a 1 to 100 character alphanumeric slug) or `url` (a supported Greenhouse board web address, including EU-hosted variants).
- `board_token` matching is case-insensitive.
- After confirming a board's existence, list its current open roles using [greenhouse/jobs](/apis/greenhouse/jobs) or query specific positions with [greenhouse/search](/apis/greenhouse/search).
- Data comes from Greenhouse and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/greenhouse/board.json`](../../../catalog/models/greenhouse/board.json) · Store page: https://www.sandbase.ai/model/greenhouse/board
