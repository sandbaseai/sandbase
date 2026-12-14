# Ashby Board API: pricing, parameters and code examples

`ashby/board` · data API · Ashby · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings with jobs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/board"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ashby/board', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ashby/board", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ashby/board", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ashby/board` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings are ignored). Exactly one of board or url. Pattern: ^https?://.  |
| `board` | string |  | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+,…  |

## Details

The Ashby Board API retrieves metadata, organization details, and department hierarchies for an employer's hosted job board on Ashby. It requires either the board's slug string or a full board URL. The response includes branding assets, total listing counts, introductory and concluding HTML descriptions, and a breakdown of teams with open position tallies.

### Use cases

- Verify that an employer's Ashby board slug exists and is active before querying individual openings.
- Inspect the department hierarchy and team names to map filter parameters for the jobs list endpoint.
- Retrieve employer branding assets, such as logo and wordmark image URLs, along with public website links.
- Monitor total open job counts to detect changes in hiring activity at a specific company.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ashby/board" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board": "ashby"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | The employer's Ashby board slug: the path segment of https://jobs.ashbyhq.com/<board> (e.g. ashby, openai, Alpaca Research, or Alpaca%20Research). Case-insensitive. Pattern: ^[A-Za-z0-9](?:(?:[A-Za-z0-9._&'+, -]/%(?:2[067BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])){0,98}(?:[A-Za-z0-9._&'+,-]/%(?:2[67BbCcDdEe]/3[0-9]/4[1-9A-Fa-f]/5[0-9AaFf]/6[1-9A-Fa-f]/7[0-9Aa])))?$. |
| `url` | string | No | A pasted board URL: https://jobs.ashbyhq.com/<board> (also /<board>/embed) or https://api.ashbyhq.com/posting-api/job-board/<board> (query strings are ignored). Exactly one of board or url. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "allow_job_post_indexing": true,
  "board": "ashby",
  "board_url": "https://jobs.ashbyhq.com/ashby",
  "custom_jobs_page_url": "https://www.ashbyhq.com/careers",
  "description_bottom_html": "<h1>Don't See a Fitting Open Role? Join our <a target=\"_blank\" rel=\"noopener noreferrer nofollow\" href=\"https://jobs.ashbyhq.com/Ashby/form/ashby-talent-comm...",
  "description_top_html": "<h1>Where we're coming from</h1><p style=\"min-height:1.5em\"><a target=\"_blank\" rel=\"noopener noreferrer nofollow\" href=\"https://www.linkedin.com/in/abhikpram...",
  "hosted_jobs_page_slug": "Ashby",
  "is_demo_org": false,
  "job_count": 65,
  "logo_url": "https://app.ashbyhq.com/api/images/org-theme-logo/4ea5f68e-c33e-4ac9-831a-e732bee4a303/64810b5d-c23a-403d-8681-24bc4e8a77a2/a1d9b646-5e96-4366-b094-059d21b23...",
  "name": "Ashby",
  "observed_at_ms": 1797262247735,
  "organization_id": "4ea5f68e-c33e-4ac9-831a-e732bee4a303",
  "public_website": "https://www.ashbyhq.com",
  "show_job_filters": true,
  "show_location_address": false,
  "show_teams": true,
  "source": "ashbyhq.com",
  "source_url": "https://jobs.ashbyhq.com/api/non-user-graphql?op=ApiOrganizationFromHostedJobsPageName",
  "teams": [
    {
      "external_name": null,
      "id": "b67880f0-4e2f-4352-8f74-9e49582a0dbf",
      "job_count": 0,
      "name": "Marketing",
      "parent_id": null
    }
  ],
  "timezone": "America/Los_Angeles",
  "wordmark_url": "https://app.ashbyhq.com/api/images/org-theme-wordmark/4ea5f68e-c33e-4ac9-831a-e732bee4a303/64810b5d-c23a-403d-8681-24bc4e8a77a2/89073957-f9a9-466c-9ff3-e2b48..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `board` | The normalized identifier slug for the employer's hosted Ashby board. |
| `job_count` | The total number of published job postings currently active on the board. |
| `name` | The display name of the employer or organization. |
| `public_website` | The URL of the company's primary corporate website. |
| `timezone` | The primary IANA timezone identifier configured for the organization. |
| `allow_job_post_indexing` | A boolean indicating whether search engines are allowed to index the employer's job postings. |
| `teams[].id` | The UUID identifier for the department or team. |
| `teams[].name` | The label of the team, corresponding to department filters in job listings. |
| `teams[].parent_id` | The UUID of the parent department, or null if the team sits at the root level. |
| `teams[].job_count` | The number of active job postings assigned specifically to this team. |

### Notes

- Requests must include exactly one lookup parameter: either `board` (the slug or URL path segment) or `url` (the full board address).
- Team names returned in `teams[].name` match the department filter names accepted by [ashby/jobs](/apis/ashby/jobs).
- The `parent_id` field within the `teams` array allows reconstructing the employer's nested departmental tree.
- Data comes from Ashby and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ashby/board.json`](../../../catalog/models/ashby/board.json) · Store page: https://www.sandbase.ai/model/ashby/board
