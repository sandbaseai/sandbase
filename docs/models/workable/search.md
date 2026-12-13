# Workable Search API: pricing, parameters and code examples

`workable/search` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Discovery across employers.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Keywords matched against title and description.  |
| `cursor` | string |  | next_cursor from the previous page; send the same filters with it.  |
| `location` | string |  | City, region or country as typed on the board.  |
| `day_range` | number |  | Only postings from the last 1, 7 or 30 days.  |
| `workplace` | array |  | Workplace.  |
| `experience` | array |  | Experience.  |
| `employment_type` | array |  | Employment type.  |

## Details

Search the public Workable job board across every employer by keyword, location, workplace, employment type, experience level and posting age; 20 postings per page with company, location, timestamps and the jobs.workable.com URL.

### When to use

Discovery across employers. Pass next_cursor back as cursor with the same filters for the next page; use board_job for one posting's full text.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page; send the same filters with it. |
| `day_range` | number | No | Only postings from the last 1, 7 or 30 days. |
| `employment_type` | array<string> | No | Employment type. |
| `experience` | array<string> | No | Experience. |
| `location` | string | No | City, region or country as typed on the board. |
| `query` | string | No | Keywords matched against title and description. |
| `workplace` | array<string> | No | Workplace. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "company": {
        "id": "02b8ecbf-46d5-4891-b7d9-cf0860a24171",
        "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/509281/logo",
        "name": "Dawn Aerospace",
        "url": "https://jobs.workable.com/company/1kuSAhMjBptxb5WVbg9dBB/jobs-at-dawn-aerospace",
        "website": "http://www.dawnaerospace.com"
      },
      "created_at": "2026-12-12T22:22:18.979Z",
      "employment_type": "Full-time",
      "id": "7ebead69-4c03-4994-9946-e8d193dda267",
      "is_featured": true,
      "language": "en",
      "location": {
        "city": "Christchurch",
        "country": "New Zealand",
        "region": "Canterbury Region"
      },
      "locations": [
        "Christchurch, Canterbury Region, New Zealand"
      ],
      "state": "published",
      "title": "Talent Acquisition Specialist",
      "updated_at": "2026-12-12T22:22:18.979Z",
      "url": "https://jobs.workable.com/view/gDKWqLabkK73jaBGhxweHH/talent-acquisition-specialist-in-christchurch-at-dawn-aerospace",
      "workplace": "on_site"
    }
  ],
  "next_cursor": "eyJzZWFyY2hBdCI6IjIwMjYtMTItMTNUMDg6NTk6NTkuOTk5WiIsIm9mZnNldCI6WzEuNSwxNzk5Mjc5MTMxMjkwLDE3NzEzNTE1MDM3NjgsImQ3MTJjNzg4LTVmYWQtNGE0Zi1iN2U3LWM4YmE2ZjJiYmU2O...",
  "observed_at_ms": 1797150633544,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "total": 174603
}
```

### Notes

- Data comes from Workable through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/search.json`](../../../catalog/models/workable/search.json) · Store page: https://www.sandbase.ai/model/workable/search
