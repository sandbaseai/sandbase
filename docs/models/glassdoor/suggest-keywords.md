# Glassdoor Suggest Keywords API: pricing, parameters and code examples

`glassdoor/suggest-keywords` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Normalize a free-text role to the job titles Glassdoor knows before search_jobs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Glassdoor Suggest Keywords API returns autocomplete suggestions for job search keywords and entities based on a provided text prefix. Each suggestion includes a display name, entity category, confidence rating, and optional job title mapping. The API requires a single input string parameter, `term`, containing the prefix to look up.

### Use cases

- Powering real-time typeahead dropdowns in job search interfaces.
- Determining whether an ambiguous keyword resolves to an employer name or a job title.
- Guiding job seekers toward standardized search queries with verified site matches.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797150586862,
  "source_url": "https://www.glassdoor.com/nav/suggestions?features=STRUCTURES&input=google",
  "suggestions": [
    {
      "category": "company",
      "confidence": 1,
      "job_title": null,
      "text": "Google"
    }
  ],
  "term": "google"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix epoch timestamp in milliseconds recording when the suggestion data was retrieved. |
| `source_url` | The internal upstream request URL used to fetch the keyword suggestions. |
| `term` | The keyword or prefix string submitted in the request. |
| `suggestions[]` | Array of autocomplete suggestion objects matching the query term. |
| `suggestions[].category` | The entity type of the suggestion, such as "company". |
| `suggestions[].confidence` | Numeric score indicating the relevance or match confidence for the suggestion. |
| `suggestions[].job_title` | The specific job title string associated with the suggestion, or null when not a job title. |
| `suggestions[].text` | The suggested label or entity name formatted for display. |

### Notes

- The `term` request parameter must contain at least one non-whitespace character.
- Returns an empty list in `suggestions` when no keyword or entity matches the prefix.
- Suggested keywords can be used directly as search queries in [glassdoor/search-jobs](/apis/glassdoor/search-jobs).
- For location autocompletion rather than job roles or employers, use [glassdoor/suggest-locations](/apis/glassdoor/suggest-locations).
- Data comes from Glassdoor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-keywords.json`](../../../catalog/models/glassdoor/suggest-keywords.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-keywords
