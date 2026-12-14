# SAM.gov Search API: pricing, parameters and code examples

`sam-gov/search` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations, special notices and contract award notices from every federal agency, by keyword, agency, notice…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sam-gov/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sam-gov/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sam-gov/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sam-gov/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort.  |
| `query` | string |  | Keyword query matched against title, solicitation number and description. Multi-word queries combine per query_mode (default: every word must match). Empty matches everything.  |
| `cursor` | string |  | Opaque cursor from a previous response's next_cursor. Bound to the same filters and page_size; valid for 24 hours; then cursor_expired.  |
| `statuses` | array |  | Notice status as SAM.gov indexes it. active = accepting responses / not yet archived; inactive = archived. Both = no status filter.  |
| `page_size` | number |  | Records per page. At most 50 when include_attachments is true.  |
| `agency_ids` | array |  | SAM.gov federal organization ids at any hierarchy level (100000000 = Dept of Defense, 300000188 = Dept of the Navy, 100006688 = Dept of Veterans Affairs). Matched as OR.  |
| `query_mode` | string |  | How the words of query must match, as SAM.gov's own keyword search offers them (upstream qMode): all = every word (SAM.gov's default), any = at least one word, exact = the phrase as written.  |
| `set_asides` | array |  | SAM.gov set-aside codes (SBA = total small business, 8A, HZC = HUBZone, SDVOSBC, WOSB, EDWOSB, ...). Matched as OR.  |
| `naics_codes` | array |  | NAICS codes or prefixes (2 to 6 digits). Matched as OR.  |
| `notice_types` | array |  | Notice types, each given by name or by its SAM.gov letter code: presolicitation (p), solicitation (o), combined_synopsis_solicitation (k), award_notice (a), sources_sought (r), special_notice (s), intent_to_bundle (i),…  |
| `published_to` | string |  | Inclusive upper bound (YYYY-MM-DD). Must not be before published_from. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `published_from` | string |  | Inclusive lower bound (YYYY-MM-DD, US Eastern calendar day) on the notice's latest publication/modification date. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `include_details` | boolean |  | Fetch each hit's notice detail (one extra upstream request per record) so naics_codes, set_aside, place_of_performance and the full description are populated. false returns summary records with detail_level=summary.  |
| `include_attachments` | boolean |  | Also list each notice's attachments (one more upstream request per record). Requires include_details and page_size <= 50.  |
| `response_deadline_to` | string |  | Inclusive upper bound (YYYY-MM-DD) on the response deadline.  |
| `response_deadline_from` | string |  | Inclusive lower bound (YYYY-MM-DD) on the response deadline.  |

## Details

This API searches active and archived US federal procurement notices published on SAM.gov, including solicitations, presolicitations, awards, and sources sought notices across all federal agencies. It accepts filtering parameters such as keywords, agency identifiers, NAICS codes, set-aside designations, notice types, and date ranges. Responses return a paginated list of procurement records enriched with descriptions, agency hierarchy, and deadline details.

### Use cases

- Monitor newly published Department of Defense solicitations matching specific NAICS industry codes.
- Track small business set-aside opportunities across federal agencies approaching their response deadlines.
- Ingest historical contract award notices and justifications for market intelligence and competitor analysis.
- Set up automated keyword alerts for specialized equipment or service requirements across active tenders.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sam-gov/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency_ids` | array<string> | No | SAM.gov federal organization ids at any hierarchy level (100000000 = Dept of Defense, 300000188 = Dept of the Navy, 100006688 = Dept of Veterans Affairs). Matched as OR. |
| `cursor` | string | No | Opaque cursor from a previous response's next_cursor. Bound to the same filters and page_size; valid for 24 hours; then cursor_expired. |
| `include_attachments` | boolean | No | Also list each notice's attachments (one more upstream request per record). Requires include_details and page_size <= 50. |
| `include_details` | boolean | No | Fetch each hit's notice detail (one extra upstream request per record) so naics_codes, set_aside, place_of_performance and the full description are populated. false returns summary records with detail_level=summary. |
| `naics_codes` | array<string> | No | NAICS codes or prefixes (2 to 6 digits). Matched as OR. |
| `notice_types` | array<string> | No | Notice types, each given by name or by its SAM.gov letter code: presolicitation (p), solicitation (o), combined_synopsis_solicitation (k), award_notice (a), sources_sought (r), special_notice (s), intent_to_bundle (i), sale_of_surplus_property (g), justification (u), foreign_government_standard (f), fair_opportunity_limited_sources (l). Empty = all. |
| `page_size` | number | No | Records per page. At most 50 when include_attachments is true. |
| `published_from` | string | No | Inclusive lower bound (YYYY-MM-DD, US Eastern calendar day) on the notice's latest publication/modification date. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `published_to` | string | No | Inclusive upper bound (YYYY-MM-DD). Must not be before published_from. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `query` | string | No | Keyword query matched against title, solicitation number and description. Multi-word queries combine per query_mode (default: every word must match). Empty matches everything. |
| `query_mode` | string | No | How the words of query must match, as SAM.gov's own keyword search offers them (upstream qMode): all = every word (SAM.gov's default), any = at least one word, exact = the phrase as written. |
| `response_deadline_from` | string | No | Inclusive lower bound (YYYY-MM-DD) on the response deadline. |
| `response_deadline_to` | string | No | Inclusive upper bound (YYYY-MM-DD) on the response deadline. |
| `set_asides` | array<string> | No | SAM.gov set-aside codes (SBA = total small business, 8A, HZC = HUBZone, SDVOSBC, WOSB, EDWOSB, ...). Matched as OR. |
| `sort` | string | No | Sort. |
| `statuses` | array<string> | No | Notice status as SAM.gov indexes it. active = accepting responses / not yet archived; inactive = archived. Both = no status filter. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "next_cursor": "s1:1:20:f2a336a24d2d0d80:1797237007",
  "page": {
    "max_records": 10000,
    "number": 0,
    "size": 20,
    "total_pages": 2281
  },
  "records": [
    {
      "agency": {
        "id": "100000000",
        "name": "DEPT OF DEFENSE"
      },
      "archive": {
        "date": "2027-01-23",
        "type": "autocustom"
      },
      "attachments": [],
      "attachments_retrieved": false,
      "award": null,
      "classification_code": "58",
      "description": "Proposed procurement for NSN 5805005211320 TELEPHONE SET:\nLine 0001 Qty 150 UI EA Deliver To: W1A8 DLA DISTRIBUTION By: 0224 DAYS ADO\nLine 0002 Qty 1 UI EA D...",
      "description_is_excerpt": false,
      "detail_level": "full",
      "history": null,
      "is_active": true,
      "is_amendment": false,
      "is_archived": false,
      "is_cancelled": false,
      "is_latest": true,
      "latest_opportunity_id": "7f882b515f7d4cb6b73ffa7ca1b08bfe",
      "modification_count": 0,
      "naics_codes": [
        "334210"
      ],
      "notice_type": "combined_synopsis_solicitation",
      "notice_type_code": "k",
      "notice_type_label": "Combined Synopsis/Solicitation",
      "office": {
        "id": "500042098",
        "name": "DLA TROOP SUPPORT"
      },
      "opportunity_id": "7f882b515f7d4cb6b73ffa7ca1b08bfe",
      "organization_hierarchy": [
        {
          "code": "9700",
          "id": "100000000",
          "level": 1,
          "name": "DEPT OF DEFENSE",
          "type": "DEPARTMENT"
        }
      ],
      "parent_opportunity_id": null,
      "place_of_performance": null,
      "points_of_contact": [
        {
          "email": "DibbsBSM@dla.mil",
          "name": "Questions regarding this solicitation should be emailed to the buyer listed in block 5 of the solicitation document which can be found under the Additional I...",
          "phone": null,
          "title": null,
          "type": "primary"
        }
      ],
      "previous_opportunity_id": null,
      "published_at": "2026-12-13T08:21:13Z",
      "response_deadline": null,
      "response_deadline_date": "2026-12-24",
      "response_deadline_local": "2026-12-24",
      "response_timezone": null,
      "set_aside": "SBA",
      "set_aside_label": "Total Small Business Set-Aside (FAR 19.5)",
      "solicitation_number": "SPE8EN27T0657",
      "source_status": "published",
      "source_url": "https://sam.gov/opp/7f882b515f7d4cb6b73ffa7ca1b08bfe/view",
      "status": "open",
      "title": "58--TELEPHONE SET",
      "updated_at": "2026-12-13T08:21:13Z",
      "version": null
    }
  ],
  "retrieved_at": "2026-12-13T08:30:08Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://sam.gov/api/prod/sgs/v1/search/?index=opp&mode=search&q=&qMode=ALL&page=0&size=20&sort=-modifiedDate&is_active=true",
  "total_count": 45613,
  "upstream_requests": 21,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_cursor` | An opaque string used to retrieve the subsequent page of search results, valid for 24 hours under the same search criteria. |
| `total_count` | The total number of procurement records matching the provided filter criteria. |
| `records[].opportunity_id` | The unique hex-encoded identifier for the notice record on SAM.gov. |
| `records[].solicitation_number` | The official agency-assigned solicitation or tender identification number. |
| `records[].notice_type` | The standardized procurement notice category, such as combined_synopsis_solicitation, presolicitation, or award_notice. |
| `records[].agency.name` | The top-level federal department or agency issuing the procurement notice. |
| `records[].naics_codes[]` | North American Industry Classification System numeric codes assigned to the procurement notice. |
| `records[].set_aside` | The federal socioeconomic set-aside program code applied to the notice, such as SBA for Total Small Business. |
| `records[].response_deadline_date` | The submission cutoff date for the notice in ISO 8601 calendar format (YYYY-MM-DD). |
| `records[].organization_hierarchy[].level` | An integer representing the tier of the issuing office within the parent federal department hierarchy. |

### Notes

- Date parameters like published_from, published_to, response_deadline_from, and response_deadline_to require YYYY-MM-DD formatting.
- Pagination uses the opaque next_cursor string from previous responses; cursors expire after 24 hours.
- Enabling include_attachments requires include_details to be true and limits page_size to a maximum of 50 records.
- To retrieve a single opportunity's complete history or attachments directly by ID, use [sam-gov/detail](/apis/sam-gov/detail).
- Data comes from SAM.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/search.json`](../../../catalog/models/sam-gov/search.json) · Store page: https://www.sandbase.ai/model/sam-gov/search
