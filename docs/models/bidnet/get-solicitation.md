# BidNet Get Solicitation API: pricing, parameters and code examples

`bidnet/get-solicitation` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read the detail of a solicitation found through `search_solicitations`, or of a pasted bidnetdirect.com solicitation URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/get-solicitation"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/get-solicitation', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/get-solicitation", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/get-solicitation", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bidnet/get-solicitation` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Reference number (e.g. 0000411581) or notice id (e.g. 444172273888). Pattern: ^[0-9]{1,20}$.  |
| `url` | string |  | A bidnetdirect.com solicitation or notice page URL; used when `id` is absent.  |
| `kind` | string |  | Optional; inferred from the id length when absent (more than 10 digits = notice).  |

## Details

The BidNet Get Solicitation API retrieves detailed information for a single public solicitation or notice from BidNet Direct. It accepts either a numeric identifier (`id`) along with an optional `kind` parameter, or the direct solicitation page `url`. Depending on whether the bid is open or closed, the endpoint returns complete public details or a summary teaser listing the locked member-only fields.

### Use cases

- Fetch full descriptions, category codes, and requirements for closed solicitations discovered via the search API.
- Parse submission deadlines, locations, and titles directly from pasted bidnetdirect.com solicitation URLs.
- Identify member-restricted fields on open bids before determining whether to acquire access.
- Track closing dates and solicitation status updates for specific public procurement opportunities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/get-solicitation" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "0000446401"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Reference number (e.g. 0000411581) or notice id (e.g. 444172273888). Pattern: ^[0-9]{1,20}$. |
| `kind` | string | No | Optional; inferred from the id length when absent (more than 10 digits = notice). |
| `url` | string | No | A bidnetdirect.com solicitation or notice page URL; used when `id` is absent. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "additional_instructions": null,
  "ai_overview": null,
  "award_requirements": [],
  "bid_intent": null,
  "bid_submission_type": null,
  "closing_date": "2026-12-30",
  "closing_date_text": "12/30/2026 01:00 PM EST",
  "contact": null,
  "delivery_point": null,
  "description": null,
  "documents_count": null,
  "general_requirements": [],
  "id": "0000446401",
  "issuing_organization": null,
  "issuing_organization_url": null,
  "kind": "solicitation",
  "location": "New York",
  "locked_fields": [
    "Issuing Organization"
  ],
  "naics_categories": null,
  "nigp_categories": null,
  "observed_at_ms": 1797262510438,
  "piggyback_contract": null,
  "publication_date": "2026-12-12",
  "publication_date_text": "12/12/2026",
  "purchasing_group_id": "8411151",
  "question_deadline_text": null,
  "questions_online": null,
  "reference_number": null,
  "solicitation_number": null,
  "solicitation_type": null,
  "source_id": null,
  "source_url": null,
  "status": "open",
  "title": "Real Estate Agent",
  "url": "https://www.bidnetdirect.com/new-york/solicitations/open-bids/Real-Estate-Agent/0000446401"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numerical identifier for the solicitation or notice, matching the request query. |
| `title` | The public title or headline describing the procurement opportunity. |
| `status` | The current state of the procurement opportunity, such as 'open'. |
| `location` | The geographic state or region associated with the opportunity. |
| `publication_date` | The date the solicitation was published, formatted as an ISO 8601 date string (YYYY-MM-DD). |
| `closing_date_text` | The exact submission deadline date, time, and timezone as displayed on the source listing. |
| `locked_fields[]` | An array of field names that require a member login on BidNet Direct and are returned as null in the response. |
| `purchasing_group_id` | The internal numerical identifier for the regional purchasing group hosting the bid. |
| `url` | The canonical web URL of the solicitation page on bidnetdirect.com. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the record data was captured. |

### Notes

- Open solicitations return teaser details with member-restricted data set to null and enumerated in `locked_fields`, whereas closed solicitations return full public specifications.
- The `id` parameter accepts 10-digit hosted solicitation IDs or 12-digit notice IDs; pass `kind` to explicitly distinguish between notice and solicitation when using other ID formats.
- Use [bidnet/search-solicitations](/apis/bidnet/search-solicitations) to query for available opportunities and obtain their IDs or page URLs before calling this endpoint.
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/get-solicitation.json`](../../../catalog/models/bidnet/get-solicitation.json) · Store page: https://www.sandbase.ai/model/bidnet/get-solicitation
