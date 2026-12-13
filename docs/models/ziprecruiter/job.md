# ZipRecruiter Job API: pricing, parameters and code examples

`ziprecruiter/job` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_jobs or company_jobs, with a card's url.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/job", "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/job', {'url': 'https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/job", {
  "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/job", sandbase.Params{
	"url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>.  |

## Details

One ZipRecruiter job posting from its detail page (/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=...): title, employer (name, ids, website, size, HQ, industries), location, salary range, employment/location types, benefits, active flag, posting and expiry dates, O*NET occupational category, full HTML description and apply routing, combining the page's JobPosting JSON-LD with its job details payload.

### When to use

After search_jobs or company_jobs, with a card's url. Any pasted ziprecruiter.com /c/.../Job/... URL with a jid works.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Video-Recorder-Remote/-in-Austin,TX?jid=d3beefb5d4f1b7ff"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f80053967bd6e71b2add7dd327b1578ea3bac053f1c628d936b51285aed7bdde",
      "capability": "jobs/job",
      "error": {
        "code": "not_found",
        "message": "ziprecruiter: job d3beefb5d4f1b7ff has no posting data on its page, which the site marks noindex; the listing has closed or expired",
        "status": 404
      },
      "feedbackRef": "a1NBB3R20xl",
      "feedbackToken": "v1.WyJmODAwNTM5NjdiZDZlNzFiMmFkZDdkZDMyN2IxNTc4ZWEzYmFjMDUzZjFjNjI4ZDkzNmI1MTI4NWFlZDdiZGRlIiwiemlwcmVjcnVpdGVyLWNvbSIsImpvYnMvam9iIiwxNzk3MTY4MjM2XQ.OgI3pNo...",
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
      "providerRequestId": "d670363a-aac2-499a-9ae8-c820ce4c57e6",
      "workflowRunId": "d670363a-aac2-499a-9ae8-c820ce4c57e6"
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
Machine-readable: [`catalog/models/ziprecruiter/job.json`](../../../catalog/models/ziprecruiter/job.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/job
