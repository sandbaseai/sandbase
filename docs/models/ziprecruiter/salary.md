# ZipRecruiter Salary API: pricing, parameters and code examples

`ziprecruiter/salary` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

salary benchmark for a title and city; not a posting's salary (that is on the job card).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/salary", "title": "Video Recorder - Remote"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/salary', {'title': 'Video Recorder - Remote'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/salary", {
  "title": "Video Recorder - Remote"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/salary", sandbase.Params{
	"title": "Video Recorder - Remote",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/salary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `title` | string | yes | Job title words, e.g. "software engineer".  |
| `location` | string |  | US city and two-letter state, "City, ST". Omit for the national estimate.  |

## Details

ZipRecruiter's annual base salary estimate for a job title in a US city (or nationally): 10th/25th/median/75th/90th percentiles in USD per year, from the Occupation JSON-LD of the public /Salaries/<Title>-Salary-in-<City>,<ST> page.

### When to use

salary benchmark for a title and city; not a posting's salary (that is on the job card).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/salary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "Video Recorder - Remote"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | No | US city and two-letter state, "City, ST". Omit for the national estimate. |
| `title` | string | Yes | Job title words, e.g. "software engineer". |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "45539d52390fbcba0d4ca3296dc37c5719624f4f82e8c2a15f720493c2661f7f",
      "capability": "jobs/salary",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a45hoM9EEb9",
      "feedbackToken": "v1.WyI0NTUzOWQ1MjM5MGZiY2JhMGQ0Y2EzMjk2ZGMzN2M1NzE5NjI0ZjRmODJlOGMyYTE1ZjcyMDQ5M2MyNjYxZjdmIiwiemlwcmVjcnVpdGVyLWNvbSIsImpvYnMvc2FsYXJ5IiwxNzk3MTY4MjM4XQ.Vt1...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "ziprecruiter-com",
      "providerRequestId": "f0c24346-8aeb-4b01-8cf0-65d0e749ab97",
      "workflowRunId": "f0c24346-8aeb-4b01-8cf0-65d0e749ab97"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from ZipRecruiter through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/salary.json`](../../../catalog/models/ziprecruiter/salary.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/salary
