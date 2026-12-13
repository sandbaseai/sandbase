# Glassdoor Suggest Keywords API: pricing, parameters and code examples

`glassdoor/suggest-keywords` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Normalize a free-text role to the job titles Glassdoor knows before search_jobs.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/suggest-keywords", "term": "google"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/suggest-keywords', {'term': 'google'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("glassdoor/suggest-keywords", {
  "term": "google"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "glassdoor/suggest-keywords", sandbase.Params{
	"term": "google",
})
```

Same call via the path form: `POST /v1/api/glassdoor/suggest-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `term` | string | yes | Job title prefix or keywords, e.g. "software". Must contain a non-whitespace character.  |

## Details

Glassdoor keyword typeahead (the site header's job box, /nav/suggestions): job-title suggestions for a prefix with the site's category and confidence.

### When to use

Normalize a free-text role to the job titles Glassdoor knows before search_jobs. Returns an empty list when the site has no suggestion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/suggest-keywords" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"term": "google"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `term` | string | Yes | Job title prefix or keywords, e.g. "software". Must contain a non-whitespace character. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1791944814578,
  "source_url": "https://www.glassdoor.com/nav/suggestions?features=STRUCTURES&input=software",
  "suggestions": [
    {
      "category": "jobtitle",
      "confidence": 1,
      "job_title": "Software Engineer",
      "text": "Software Engineer"
    }
  ],
  "term": "software"
}
```

### Notes

- Data comes from Glassdoor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-keywords.json`](../../../catalog/models/glassdoor/suggest-keywords.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-keywords
