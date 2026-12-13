# SAM.gov Detail API: pricing, parameters and code examples

`sam-gov/detail` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in https://sam.gov/opp/{id}/view): full description, deadlines, NAICS, set-aside, place of performance,…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/detail", "opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/detail', {'opportunity_id': 'a9da8c51e84a4b72a9897a6f483845e3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/detail", {
  "opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/detail", sandbase.Params{
	"opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3",
})
```

Same call via the path form: `POST /v1/api/sam-gov/detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `fresh` | boolean |  | Always true in practice: every call goes to SAM.gov live with a cache-busting parameter; the workflow keeps no cache.  |
| `opportunity_id` | string | yes | SAM.gov notice id. Each published version (original or amendment) has its own id; is_latest/latest_opportunity_id in the record point at the current version. Pattern: ^[0-9a-fA-F]{32}$.  |
| `include_history` | boolean |  | Include the version history (original notice and every amendment) as record.history.  |
| `include_attachments` | boolean |  | List attachments (title, download URL, size, type). Contents are never fetched.  |

## Details

Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in https://sam.gov/opp/{id}/view): full description, deadlines, NAICS, set-aside, place of performance, points of contact, award data, attachments (titles and download URLs only) and optionally the amendment history.

### When to use

Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in https://sam.gov/opp/{id}/view): full description, deadlines, NAICS, set-aside, place of performance, points of contact, award data, attachments (titles and download URLs only) and optionally the amendment history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fresh` | boolean | No | Always true in practice: every call goes to SAM.gov live with a cache-busting parameter; the workflow keeps no cache. |
| `include_attachments` | boolean | No | List attachments (title, download URL, size, type). Contents are never fetched. |
| `include_history` | boolean | No | Include the version history (original notice and every amendment) as record.history. |
| `opportunity_id` | string | Yes | SAM.gov notice id. Each published version (original or amendment) has its own id; is_latest/latest_opportunity_id in the record point at the current version. Pattern: ^[0-9a-fA-F]{32}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "fresh": true,
  "next_cursor": null,
  "records": [
    {
      "agency": {
        "id": "500020367",
        "name": "500020367"
      },
      "archive": {
        "date": "2026-09-30",
        "type": "auto15"
      },
      "attachments": [],
      "attachments_retrieved": false,
      "award": null,
      "classification_code": "J041",
      "description": "Combined Synopsis/Solicitation\n\nAFLCMC/PZI Installation Contracting Support\n\nWright Patterson AFB, OH 45433\n\nDate: 2 SEP 2026\n\nTitle: AFIT HVAC CLEANING\n\nReq...",
      "description_is_excerpt": false,
      "detail_level": "full",
      "history": null,
      "is_active": true,
      "is_amendment": false,
      "is_archived": false,
      "is_cancelled": false,
      "is_latest": false,
      "latest_opportunity_id": "e4b01867044a4f0b9b56d506297ba84b",
      "modification_count": null,
      "naics_codes": [
        "561790"
      ],
      "notice_type": "combined_synopsis_solicitation",
      "notice_type_code": "k",
      "notice_type_label": "Combined Synopsis/Solicitation",
      "office": null,
      "opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3",
      "organization_hierarchy": [],
      "parent_opportunity_id": null,
      "place_of_performance": {
        "city": {
          "code": "OH-05",
          "name": "Wright Patterson AFB"
        },
        "country": {
          "code": "USA",
          "name": "UNITED STATES"
        },
        "state": {
          "code": "OH",
          "name": "Ohio"
        },
        "street_address": null,
        "zip": "45433"
      },
      "points_of_contact": [
        {
          "email": "contact@example.gov",
          "name": "Adam Holden",
          "phone": null,
          "title": null,
          "type": "primary"
        }
      ],
      "previous_opportunity_id": null,
      "published_at": "2026-09-02T16:47:56Z",
      "response_deadline": "2026-09-15T16:00:00Z",
      "response_deadline_date": "2026-09-15",
      "response_deadline_local": "2026-09-15T12:00:00-04:00",
      "response_timezone": "America/New_York",
      "set_aside": "SBA",
      "set_aside_label": "Total Small Business Set-Aside (FAR 19.5)",
      "solicitation_number": "FA860126Q0141",
      "source_status": "published",
      "source_url": "https://sam.gov/opp/a9da8c51e84a4b72a9897a6f483845e3/view",
      "status": "open",
      "title": "HVAC CLEANING",
      "updated_at": "2026-09-03T14:54:09Z",
      "version": "2"
    }
  ],
  "retrieved_at": "2026-09-09T00:00:00Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-09-03T14:54:09Z",
  "upstream_requests": 1,
  "warnings": [
    "notice a9da8c51e84a4b72a9897a6f483845e3: organization lookup unavailable; agency name falls back to the organization id"
  ]
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/detail.json`](../../../catalog/models/sam-gov/detail.json) · Store page: https://www.sandbase.ai/model/sam-gov/detail
