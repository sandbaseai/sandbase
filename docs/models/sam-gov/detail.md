# SAM.gov Detail API: pricing, parameters and code examples

`sam-gov/detail` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in https://sam.gov/opp/{id}/view): full description, deadlines, NAICS, set-aside, place of performance,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves full details for a single federal contract opportunity or solicitation from SAM.gov using its 32-character notice ID. It returns solicitation metadata, descriptions, agency hierarchies, response deadlines, points of contact, and optional attachment lists or amendment histories. You can find opportunities to query using [sam-gov/search](/apis/sam-gov/search).

### Use cases

- Retrieve the full solicitation description, deadlines, and set-aside requirements for a specific federal contract opportunity.
- Check whether a specific notice version is current or has been superseded by an amendment using the latest opportunity reference.
- List attachment metadata and download URLs for tender specifications, statements of work, or solicitation packages.
- Extract buyer contact information and agency organizational hierarchy to route procurement leads to sales teams.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "fresh": true,
  "next_cursor": null,
  "records": [
    {
      "agency": {
        "id": "100000000",
        "name": "DEPT OF DEFENSE"
      },
      "archive": {
        "date": "2026-09-30",
        "type": "auto15"
      },
      "attachments": [
        {
          "access": "public",
          "attachment_id": "3a581e3518864c06b73a568b2cf93b11",
          "deleted": false,
          "kind": "file",
          "mime_type": ".docx",
          "posted_at": "2026-09-02T16:47:56Z",
          "resource_id": "1e976d5f6e5d4f3caec760acbdd91501",
          "size_bytes": 209920,
          "source_url": "https://sam.gov/api/prod/opps/v3/opportunities/resources/files/1e976d5f6e5d4f3caec760acbdd91501/download?&token=",
          "title": "PWS HVAC-2 SEP.docx"
        }
      ],
      "attachments_retrieved": true,
      "award": null,
      "classification_code": "J041",
      "description": "Combined Synopsis/Solicitation\n\nAFLCMC/PZI Installation Contracting Support\n\nWright Patterson AFB, OH 45433\n\nDate: 2 SEP 2026\n\nTitle: AFIT HVAC CLEANING\n\nReq...",
      "description_is_excerpt": false,
      "detail_level": "full",
      "history": null,
      "is_active": false,
      "is_amendment": false,
      "is_archived": true,
      "is_cancelled": false,
      "is_latest": false,
      "latest_opportunity_id": "e36970abe5304bca87efd974ec7bd6bf",
      "modification_count": null,
      "naics_codes": [
        "561790"
      ],
      "notice_type": "combined_synopsis_solicitation",
      "notice_type_code": "k",
      "notice_type_label": "Combined Synopsis/Solicitation",
      "office": {
        "id": "500020367",
        "name": "FA8601  AFLCMC PZIO"
      },
      "opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3",
      "organization_hierarchy": [
        {
          "code": null,
          "id": "100000000",
          "level": 1,
          "name": "DEPT OF DEFENSE",
          "type": null
        }
      ],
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
          "email": "adam.holden.1@us.af.mil",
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
      "source_status": "published,archived",
      "source_url": "https://sam.gov/opp/a9da8c51e84a4b72a9897a6f483845e3/view",
      "status": "closed",
      "title": "HVAC CLEANING",
      "updated_at": "2026-10-01T05:07:47Z",
      "version": "2"
    }
  ],
  "retrieved_at": "2026-12-13T08:30:05Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-10-01T05:07:47Z",
  "upstream_requests": 3,
  "warnings": [
    "this notice version has been superseded; the current version is e36970abe5304bca87efd974ec7bd6bf"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].opportunity_id` | The 32-character hexadecimal unique identifier of the specific notice or amendment version. |
| `records[].is_latest` | Boolean indicating whether this opportunity record represents the current active version of the notice. |
| `records[].latest_opportunity_id` | The 32-character identifier pointing to the latest version of this opportunity if this record has been superseded. |
| `records[].solicitation_number` | The official procurement identifier or solicitation code assigned by the issuing agency. |
| `records[].response_deadline` | The deadline for proposal submissions formatted as an ISO 8601 UTC timestamp. |
| `records[].attachments[].source_url` | The direct SAM.gov URL for downloading the solicitation attachment file. |
| `records[].attachments[].size_bytes` | The file size of the attachment expressed in bytes. |
| `records[].set_aside` | The federal procurement set-aside program code applied to the opportunity, such as SBA for small businesses. |
| `records[].points_of_contact[].email` | Email address of the designated contracting officer or point of contact. |
| `records[].organization_hierarchy[].name` | The name of the government department or command at each level of the agency hierarchy. |

### Notes

- The opportunity_id parameter must be a 32-character hexadecimal string matching the pattern ^[0-9a-fA-F]{32}$.
- Attachment file contents are not returned directly; the API returns file metadata and external download links via records[].attachments[].source_url.
- Each amendment receives a unique opportunity_id; inspect records[].is_latest and warnings to determine if the notice has been superseded.
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/detail.json`](../../../catalog/models/sam-gov/detail.json) · Store page: https://www.sandbase.ai/model/sam-gov/detail
