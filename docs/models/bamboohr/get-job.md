# BambooHR Careers Job Details API: pricing, parameters and code examples

`bamboohr/get-job` · data API · BambooHR Careers · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bamboohr-careers.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bamboohr%2Fget-job#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Reading the full description, location, experience, and status of a specific job ID from list_jobs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bamboohr%2Fget-job#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bamboohr%2Fget-job#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bamboohr/get-job", "company": "armstrongfluidtechnology", "job_id": "452"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bamboohr/get-job', {'company': 'armstrongfluidtechnology', 'job_id': '452'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bamboohr/get-job", {
  "company": "armstrongfluidtechnology",
  "job_id": "452"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "bamboohr/get-job", sandbase.Params{
		"company": "armstrongfluidtechnology",
		"job_id": "452",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bamboohr/get-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `job_id` | string | yes | BambooHR job opening ID (e.g. 117). Pattern: ^[a-zA-Z0-9]+$.  |
| `company` | string | yes | Employer's BambooHR subdomain slug. Pattern: ^[a-zA-Z0-9][a-zA-Z0-9-]{0,62}$.  |

## Details

The BambooHR Careers Get Job API retrieves comprehensive details and the raw HTML description for an individual job posting hosted on BambooHR. It requires the employer's BambooHR subdomain slug and the specific job opening ID. This endpoint is typically used after discovering job IDs via [bamboohr/list-jobs](list-jobs.md).

### Use cases

- Displaying the full rich-text job description and responsibilities on an external job board.
- Extracting location details like city, state, postal code, and country for geographical filtering.
- Checking the current opening status and minimum experience requirements for a specific role.
- Retrieving direct URLs and application page links for a target job posting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bamboohr/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "armstrongfluidtechnology", "job_id": "406"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | Employer's BambooHR subdomain slug. Pattern: ^[a-zA-Z0-9][a-zA-Z0-9-]{0,62}$. |
| `job_id` | string | Yes | BambooHR job opening ID (e.g. 117). Pattern: ^[a-zA-Z0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "city": "Bengaluru",
  "company": "armstrongfluidtechnology",
  "compensation": null,
  "country": "India",
  "date_posted": "2025-07-24",
  "department": "Sales Support",
  "department_id": "21275",
  "description_html": "<p>The Position provides Support and co-ordination for smooth process of sales enablement and order fulfilment by addressing the customer enquiries, best pra...",
  "employment_status": "Full-Time Permanent",
  "id": "406",
  "location_type": "0",
  "minimum_experience": "Entry-level",
  "postal_code": "560 046",
  "source_url": "https://armstrongfluidtechnology.bamboohr.com/careers/406/detail",
  "state": "Karnataka",
  "status": "Open",
  "title": "Graduate Engineer Trainee, Sales Support",
  "url": "https://armstrongfluidtechnology.bamboohr.com/careers/406"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique identifier for the job opening as a string. |
| `title` | Official job title for the position. |
| `description_html` | Complete job description formatted in HTML. |
| `date_posted` | Date the job was published, formatted as YYYY-MM-DD. |
| `status` | Current listing status, such as Open. |
| `employment_status` | Type of employment, such as Full-Time Permanent. |
| `minimum_experience` | Required candidate experience level, such as Entry-level. |
| `city` | City where the job is located. |
| `url` | Canonical public URL for the job listing on the company's BambooHR career site. |

### Notes

- The 'company' parameter must be an alphanumeric subdomain slug between 1 and 63 characters.
- The 'job_id' parameter must be alphanumeric and can be discovered using [bamboohr/list-jobs](list-jobs.md).
- Fields without assigned values, such as 'compensation', return null.
- Data comes from BambooHR Careers and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bamboohr/get-job.json`](../../../catalog/models/bamboohr/get-job.json) · Store page: https://www.sandbase.ai/model/bamboohr/get-job
