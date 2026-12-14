# Ashby Job API: pricing, parameters and code examples

`ashby/job` · data API · Ashby · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When you have a posting id from jobs (items[].id) or a pasted jobs.ashbyhq.com posting or /application URL and need the description, compensation details or the questions the application form asks.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ashby/job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ashby/job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ashby/job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ashby/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted posting URL https://jobs.ashbyhq.com/<board>/<job_id> or its /application form page (query strings are ignored; an /application URL turns on application_form). Exactly one of url or board+job_id. Pattern:…  |
| `board` | string |  | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+,…  |
| `job_id` | string |  | Posting UUID from jobs items[].id or the /<board>/<job_id> path. Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$.  |
| `application_form` | boolean |  | Also return the application form's questions (one more request). Defaults to true for a pasted /application URL, false otherwise.  |

## Details

This API retrieves detailed data for a single job posting hosted on Ashby, including full descriptions, compensation tiers, and location criteria. It requires either a job's board slug and job ID or a direct jobs.ashbyhq.com posting URL. Optionally, it can extract application form questions by setting a boolean flag.

### Use cases

- Extract structured salary tiers and compensation philosophy for market benchmarking.
- Import clean job descriptions in both plain text and HTML formats into internal applicant tracking tools.
- Identify geographic constraints and remote eligibility requirements for job board aggregators.
- Inspect job application questions and required fields before directing candidates to apply.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ashby/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board": "ashby", "job_id": "38281574-0880-473a-a4f1-bfbb7eedfa18"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_form` | boolean | No | Also return the application form's questions (one more request). Defaults to true for a pasted /application URL, false otherwise. |
| `board` | string | No | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]/%(?:2[067BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]/%(?:2[67BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])))?$. |
| `job_id` | string | No | Posting UUID from jobs items[].id or the /<board>/<job_id> path. Pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$. |
| `url` | string | No | A pasted posting URL https://jobs.ashbyhq.com/<board>/<job_id> or its /application form page (query strings are ignored; an /application URL turns on application_form). Exactly one of url or board+job_id. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "applicant_location_requirements": [
    "Canada"
  ],
  "application_deadline": null,
  "application_limit_callout_html": "<p>Please note: to ensure that candidates select the most relevant jobs for their skills, we have set up limits to the number of times candidates can apply. ...",
  "apply_url": "https://jobs.ashbyhq.com/ashby/38281574-0880-473a-a4f1-bfbb7eedfa18/application",
  "base_salary": null,
  "board": "ashby",
  "board_url": "https://jobs.ashbyhq.com/ashby",
  "compensation": {
    "philosophy_html": "<p style=\"min-height:1.5em\">The posted range represents the typical compensation range for this role. To determine actual compensation we review the market r...",
    "salary_summary": "$120K - $172.5K",
    "tier_guide_url": null,
    "tier_summary": "$120K – $172.5K • Offers Equity • Multiple Ranges",
    "tiers": [
      {
        "id": "aa6e92e0-d18a-4169-87f5-29ac2d33ddc1",
        "tier_summary": "Salary (no variable/bonus) $120K – $150K • Offers Equity",
        "title": "US Average"
      }
    ]
  },
  "date_posted": "2026-06-24",
  "department": "Customer Success",
  "department_external_name": "Customer Success",
  "description_html": "<h2><strong>About this Role</strong></h2><p style=\"min-height:1.5em\">Hi, I’m <a target=\"_blank\" rel=\"noopener noreferrer nofollow\" href=\"https://www.linkedin...",
  "description_text": "About this Role\nHi, I’m Denise, and I’m the Head of High-Touch (Mid-Market) Customer Success at Ashby. Our team is passionate about shaping and scaling an ex...",
  "employment_type": "FullTime",
  "id": "38281574-0880-473a-a4f1-bfbb7eedfa18",
  "is_confidential": false,
  "is_listed": true,
  "job_location_type": "TELECOMMUTE",
  "job_url": "https://jobs.ashbyhq.com/ashby/38281574-0880-473a-a4f1-bfbb7eedfa18",
  "location": "Remote - US",
  "location_address": null,
  "observed_at_ms": 1797262250676,
  "organization_id": "4ea5f68e-c33e-4ac9-831a-e732bee4a303",
  "organization_name": "Ashby",
  "secondary_locations": [
    "Remote - Canada"
  ],
  "source": "ashbyhq.com",
  "source_url": "https://jobs.ashbyhq.com/ashby/38281574-0880-473a-a4f1-bfbb7eedfa18",
  "team_names": [
    "Customer Success"
  ],
  "title": "Mid-Market Customer Success Manager - Americas",
  "workplace_type": "Remote"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique UUID identifier of the job posting. |
| `title` | The official job title published for the role. |
| `description_text` | The full body of the job posting rendered as plain text. |
| `description_html` | The raw HTML markup of the job description. |
| `compensation.salary_summary` | A high-level text summary of the overall salary range for the position. |
| `compensation.tiers[]` | A list of role-specific compensation ranges differentiated by location or level, including equity status. |
| `applicant_location_requirements[]` | Countries or regions where applicants must reside to be eligible for the role. |
| `workplace_type` | The working model for the role, such as Remote or On-site. |
| `apply_url` | The direct web URL where candidates submit their application. |
| `date_posted` | The publication date of the posting in ISO 8601 (YYYY-MM-DD) format. |

### Notes

- Supply either a full posting URL via 'url' or both 'board' and 'job_id'; passing an application URL automatically enables form question extraction.
- Posting IDs can be discovered across an organization using the [ashby/jobs](/apis/ashby/jobs) API.
- This endpoint is strictly read-only and cannot be used to submit candidate applications.
- Data comes from Ashby and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/job.json`](../../../catalog/models/ashby/job.json) · Store page: https://www.sandbase.ai/model/ashby/job
