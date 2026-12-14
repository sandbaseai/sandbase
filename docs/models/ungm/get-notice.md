# UNGM Get Notice API: pricing, parameters and code examples

`ungm/get-notice` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_notices, with a row's `notice_id`, or when given a `https://www.ungm.org/Public/Notice/<id>` URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/get-notice", "notice": "315702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ungm/get-notice', {'notice': '315702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ungm/get-notice", {
  "notice": "315702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ungm/get-notice", sandbase.Params{
	"notice": "315702",
})
```

Same call via the path form: `POST /v1/api/ungm/get-notice` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `notice` | string | yes | UNGM notice id (`315702`) or notice URL (`https://www.ungm.org/Public/Notice/315702`).  |

## Details

The UNGM Get Notice API retrieves comprehensive details for a specific United Nations procurement notice. It accepts either a numeric UNGM notice ID or a full UNGM notice URL as input. The response provides metadata including publishing agency, deadlines, contact details, solicitation documents, and revision history.

### Use cases

- Retrieve detailed tender requirements after discovering notices using the search endpoint.
- Extract direct document URLs and agency submission links to automate bid packet downloads.
- Monitor deadline changes and scope updates via the revision log for an active procurement process.
- Map procurement contact information and vendor registration requirements for supplier outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ungm/get-notice" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"notice": "315702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `notice` | string | Yes | UNGM notice id (`315702`) or notice URL (`https://www.ungm.org/Public/Notice/315702`). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agency": "UNDP",
  "beneficiary_countries": [
    "Lao People's Democratic Republic"
  ],
  "can_express_interest_on_ungm": false,
  "contacts": [
    {
      "email": "kongthanou.khanthavixay@undp.org",
      "fields": {
        "Email address": "kongthanou.khanthavixay@undp.org",
        "Surname": "Kongthanou Khanthavixay"
      },
      "name": "Kongthanou Khanthavixay"
    }
  ],
  "deadline_local": "2026-10-08T12:59:00",
  "deadline_text": "08-Oct-2026 12:59 (GMT -4.00)",
  "deadline_utc": "2026-10-08T16:59:00Z",
  "deadline_utc_offset": "-04:00",
  "description_html": "<div>Interested suppliers must submit their offer directly in the system as instructed in the solicitation document, following the instructions in the availa...",
  "description_text": "Interested suppliers must submit their offer directly in the system as instructed in the solicitation document, following the instructions in the available u...",
  "links": [
    {
      "description": "Supplier Registration",
      "url": "https://estm.fa.em2.oraclecloud.com/fscmUI/redwood/supplier-registration/register-supplier/register-supplier-verification?id=TUW16eK6qcXz5sBIxAPKMoYCOHny7Fmc..."
    }
  ],
  "notice_id": 315702,
  "notice_type": "Request for quotation",
  "observed_at_ms": 1797168228745,
  "published_on": "2026-09-24",
  "reference": "UNDP-LAO-00748,1",
  "registration_level": "Basic",
  "revisions": [
    {
      "edited_by": "etendering.support@undp.org",
      "edited_on": "24-Sep-2026 18:02",
      "reason": "To update the delivery timeframe"
    }
  ],
  "source_url": "https://www.ungm.org/Public/Notice/315702",
  "title": "RFQ_012_2026_National Supplier to supply Solar Pumps & Drinking Water",
  "unspsc_codes": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `notice_id` | The numeric identifier for the procurement notice on the UNGM platform. |
| `agency` | The acronym or name of the United Nations entity issuing the tender, such as UNDP. |
| `beneficiary_countries[]` | List of countries or territories intended to receive the procured goods or services. |
| `deadline_utc` | Submission deadline formatted in ISO 8601 UTC time. |
| `deadline_utc_offset` | The UTC offset applied to the local submission deadline, formatted as ±HH:MM. |
| `contacts[]` | List of procurement officers and focal points, including names and email addresses. |
| `links[]` | External web links to agency tender portals, documents, and registration systems. |
| `registration_level` | The vendor registration tier required on UNGM to participate in the tender. |
| `revisions[]` | Log of notice amendments, including who made the edit, the date, and the stated reason. |

### Notes

- Accepts either a raw numeric notice ID (e.g., `315702`) or a full URL path (`https://www.ungm.org/Public/Notice/315702`) in the `notice` parameter.
- Returns a not found error if the provided identifier does not correspond to an existing notice.
- Pair with [ungm/search-notices](/apis/ungm/search-notices) to find relevant `notice_id` values across UN agencies.
- To interpret or search the classifications in `unspsc_codes`, refer to [ungm/search-unspsc](/apis/ungm/search-unspsc).
- Data comes from UNGM and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/get-notice.json`](../../../catalog/models/ungm/get-notice.json) · Store page: https://www.sandbase.ai/model/ungm/get-notice
