# SAM.gov Search API: pricing, parameters and code examples

`sam-gov/search` · data API · SAM.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations, special notices and contract award notices from every federal agency, by keyword, agency, notice…

## Pricing

- **$0.01 per call** (USD)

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

Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations, special notices and contract award notices from every federal agency, by keyword, agency, notice status, publication date, NAICS, set-aside, notice type and response deadline. Returns one page (default 20, max 100) with an opaque cursor for the next page. By default each hit is enriched with its full notice detail (NAICS, set-aside, place of performance, full description).

### When to use

Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations, special notices and contract award notices from every federal agency, by keyword, agency, notice status, publication date, NAICS, set-aside, notice type and response deadline. Returns one page (default 20, max 100) with an opaque cursor for the next page. By default each hit is enriched with its full notice detail (NAICS, set-aside, place of performance, full description).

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "next_cursor": "s1:1:2:c88f395baad286d7:1788986400",
  "page": {
    "max_records": 10000,
    "number": 0,
    "size": 2,
    "total_pages": 458
  },
  "records": [
    {
      "agency": {
        "id": "100000000",
        "name": "DEPT OF DEFENSE"
      },
      "archive": null,
      "attachments": [],
      "attachments_retrieved": false,
      "award": null,
      "classification_code": null,
      "description": "The Naval Air Warfare Center Aircraft Division (NAWC-AD) is officially releasing a Request for Quote (RFQ) for a Firm Fixed Price (FFP) contract on a competi...",
      "description_is_excerpt": true,
      "detail_level": "summary",
      "history": null,
      "is_active": true,
      "is_amendment": false,
      "is_archived": null,
      "is_cancelled": false,
      "is_latest": null,
      "latest_opportunity_id": null,
      "modification_count": 0,
      "naics_codes": [],
      "notice_type": "solicitation",
      "notice_type_code": "o",
      "notice_type_label": "Solicitation",
      "office": {
        "id": "100255266",
        "name": "NAVAIR WARFARE CTR AIRCRAFT DIV"
      },
      "opportunity_id": "d4b105e622e348b8ad8af095acaa7648",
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
      "points_of_contact": [],
      "previous_opportunity_id": null,
      "published_at": "2026-09-09T19:14:30Z",
      "response_deadline": "2026-10-01T19:00:00Z",
      "response_deadline_date": "2026-10-01",
      "response_deadline_local": "2026-10-01T15:00:00-04:00",
      "response_timezone": "America/New_York",
      "set_aside": null,
      "set_aside_label": null,
      "solicitation_number": "N6833526Q1069",
      "source_status": "active",
      "source_url": "https://sam.gov/opp/d4b105e622e348b8ad8af095acaa7648/view",
      "status": "open",
      "title": "Cart Adapter",
      "updated_at": "2026-09-09T19:14:30Z",
      "version": null
    }
  ],
  "retrieved_at": "2026-09-09T00:00:00Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://sam.gov/api/prod/sgs/v1/search/?index=opp&mode=search&q=cybersecurity&page=0&size=2&sort=-modifiedDate&is_active=true",
  "total_count": 916,
  "upstream_requests": 1,
  "warnings": [
    "include_details=false: naics_codes, set_aside, place_of_performance and attachments are not populated on summary records"
  ]
}
```

### Notes

- Data comes from SAM.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sam-gov/search.json`](../../../catalog/models/sam-gov/search.json) · Store page: https://www.sandbase.ai/model/sam-gov/search
