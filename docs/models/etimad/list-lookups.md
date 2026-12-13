# Etimad Tenders List Lookups API: pricing, parameters and code examples

`etimad/list-lookups` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To get valid ids for search_tenders, search_announcements, search_prequalifications and search_future_projects filters, or to map an id back to its label.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/list-lookups", "kind": "regions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/list-lookups', {'kind': 'regions'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etimad/list-lookups", {
  "kind": "regions"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etimad/list-lookups", sandbase.Params{
	"kind": "regions",
})
```

Same call via the path form: `POST /v1/api/etimad/list-lookups` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string | yes | Kind.  |
| `limit` | number |  | Maximum items to return (default: all; agencies default 200).  |
| `query` | string |  | Case-insensitive substring filter on the label (applied locally).  |
| `activity_id` | number |  | Required for kind=sub_activities: the main activity id.  |

## Details

Filter vocabularies behind the Etimad visitor search: regions (13 Saudi regions), activities (main activities), sub_activities (needs activity_id), agencies (about 1,800 government agencies with their 12-digit codes; use `query` to narrow), tender_types (13 types) and announcement_types (direct buy, limited tender). Ids are returned as strings exactly as the site uses them. Arabic labels only (the site has no English names).

### When to use

To get valid ids for search_tenders, search_announcements, search_prequalifications and search_future_projects filters, or to map an id back to its label.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/list-lookups" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kind": "regions"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_id` | number | No | Required for kind=sub_activities: the main activity id. |
| `kind` | string | Yes | Kind. |
| `limit` | number | No | Maximum items to return (default: all; agencies default 200). |
| `query` | string | No | Case-insensitive substring filter on the label (applied locally). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 13,
  "items": [
    {
      "group": null,
      "id": "1",
      "name": "منطقة الرياض"
    }
  ],
  "kind": "regions",
  "observed_at_ms": 1791131852072,
  "source_url": "https://tenders.etimad.sa/Tender/GetAreasAsync",
  "total": 13
}
```

### Notes

- Data comes from Etimad Tenders through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/list-lookups.json`](../../../catalog/models/etimad/list-lookups.json) · Store page: https://www.sandbase.ai/model/etimad/list-lookups
