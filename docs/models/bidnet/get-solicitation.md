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

One solicitation or notice detail page. Give `id` (the 10-digit reference number of a BidNet-hosted solicitation such as 0000411581, or the 12-digit id of an aggregated statewide/federal notice such as 444172273888; `kind` disambiguates ids of other lengths) or the detail page `url` from `search_solicitations`. Closed BidNet-hosted solicitations return the full public notice: reference number, issuing organization, type, solicitation number, source id, location, delivery point, piggyback flag, description, publication / question / closing dates, buyer contact, requirements, submission type, instructions and the NIGP and/or NAICS categories (one extra request). Open solicitations and notices are teasers: title, location, publication and closing dates (notices also an AI overview, closed notices also the description and the originating portal's `source_url`); fields the site shows to registered members only are null and named in `locked_fields`, with partial coverage. An unknown id is `not_found`.

### When to use

Read the detail of a solicitation found through `search_solicitations`, or of a pasted bidnetdirect.com solicitation URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/get-solicitation" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Reference number (e.g. 0000411581) or notice id (e.g. 444172273888). Pattern: ^[0-9]{1,20}$. |
| `kind` | string | No | Optional; inferred from the id length when absent (more than 10 digits = notice). |
| `url` | string | No | A bidnetdirect.com solicitation or notice page URL; used when `id` is absent. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "additional_instructions": "Submit by email to purchasing@asd20.org",
  "ai_overview": null,
  "award_requirements": [
    "All or None Award"
  ],
  "bid_intent": "Not Available",
  "bid_submission_type": "Physical Bid Submission",
  "closing_date": "2026-03-03",
  "closing_date_text": "03/03/2026 02:00 PM MST",
  "contact": {
    "email": "zoran.vidic@asd20.org",
    "name": "Zoran Vidic",
    "phone": "7192341275"
  },
  "delivery_point": "1110 Chapel Hills Drive, Colorado Springs, CO 80920",
  "description": "The Academy District 20 IT Department is seeking proposals from experienced Internet Service Providers (ISPs) to provide internet connectivity to and from ou...",
  "documents_count": 2,
  "general_requirements": [
    "Insurance Required"
  ],
  "id": "0000411581",
  "issuing_organization": "Academy District 20",
  "issuing_organization_url": "https://www.bidnetdirect.com/academy-school-district-twenty",
  "kind": "solicitation",
  "location": "United States, Colorado, El Paso County",
  "locked_fields": [],
  "nigp_categories": [
    {
      "code": "208",
      "depth": 1,
      "name": "COMPUTER SOFTWARE FOR MICROCOMPUTERS, SYSTEMS, INCLUDING CLOUD-BASED (PREPROGRAMMED)"
    }
  ],
  "observed_at_ms": 1791631956798,
  "piggyback_contract": "No",
  "publication_date": "2026-02-03",
  "publication_date_text": "02/03/2026 02:50 PM MST",
  "purchasing_group_id": "8409951",
  "question_deadline_text": "02/11/2026 02:00 PM MST",
  "questions_online": "No",
  "reference_number": "0000411581",
  "solicitation_number": "RFP 26-ZV-0202",
  "solicitation_type": "RFP - Request for Proposal (Formal)",
  "source_id": "PU.AG.USA.1987.C18115751",
  "source_url": null,
  "status": "closed",
  "title": "RFP 26-ZV-0202 - Internet Service Provider for EAC Data Center",
  "url": "https://www.bidnetdirect.com/colorado/academy-school-district-twenty/solicitations/Internet-Service-Provider-for-EAC-Data-Center/0000411581"
}
```

### Notes

- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/get-solicitation.json`](../../../catalog/models/bidnet/get-solicitation.json) · Store page: https://www.sandbase.ai/model/bidnet/get-solicitation
