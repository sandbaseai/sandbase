# Glassdoor Suggest Employers API: pricing, parameters and code examples

`glassdoor/suggest-employers` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve an employer name to its Glassdoor employer id, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/suggest-employers", "term": "google"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/suggest-employers', {'term': 'google'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("glassdoor/suggest-employers", {
  "term": "google"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "glassdoor/suggest-employers", sandbase.Params{
	"term": "google",
})
```

Same call via the path form: `POST /v1/api/glassdoor/suggest-employers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `term` | string | yes | Employer name or prefix, e.g. "google". Must contain a non-whitespace character.  |

## Details

Glassdoor employer autocomplete (the site header's company box): employers matching a term with their Glassdoor employer id, full and short names, square logo and website domain.

### When to use

Resolve an employer name to its Glassdoor employer id, e.g. to filter search_jobs by employer_id. Returns an empty list for an unknown term.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/suggest-employers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"term": "google"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `term` | string | Yes | Employer name or prefix, e.g. "google". Must contain a non-whitespace character. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "employers": [
    {
      "id": 9079,
      "logo_url": "https://media.glassdoor.com/sqlm/9079/google-squarelogo-1441130773284.png",
      "name": "Google Inc.",
      "short_name": "Google",
      "website": "www.google.com"
    }
  ],
  "observed_at_ms": 1791944809715,
  "source_url": "https://www.glassdoor.com/autocomplete/employers?term=google",
  "term": "google"
}
```

### Notes

- Data comes from Glassdoor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-employers.json`](../../../catalog/models/glassdoor/suggest-employers.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-employers
