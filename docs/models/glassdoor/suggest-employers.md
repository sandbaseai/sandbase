# Glassdoor Suggest Employers API: pricing, parameters and code examples

`glassdoor/suggest-employers` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve an employer name to its Glassdoor employer id, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API provides employer autocomplete suggestions matching a search term from Glassdoor. It accepts a company name or prefix string and returns matching employers with their identifiers, full names, short names, logo URLs, and website domains.

### Use cases

- Resolve user-entered company text into a verified Glassdoor employer ID.
- Obtain employer IDs to filter job listings in the [glassdoor/search-jobs](/apis/glassdoor/search-jobs) API.
- Implement a company name autocomplete dropdown in search interfaces.
- Fetch official company website domains and logo image URLs for company profile displays.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1797150586756,
  "source_url": "https://www.glassdoor.com/autocomplete/employers?term=google",
  "term": "google"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `employers[]` | List of employer objects matching the queried search term. |
| `employers[].id` | The unique numerical identifier for the employer on Glassdoor. |
| `employers[].logo_url` | URL pointing to the employer's square logo image. |
| `employers[].name` | The full legal or registered name of the employer. |
| `employers[].short_name` | The common or abbreviated brand name of the employer. |
| `employers[].website` | The primary website domain or address for the employer. |
| `observed_at_ms` | Unix timestamp in milliseconds when the autocomplete response was observed. |
| `source_url` | The Glassdoor endpoint URL used to retrieve the suggestion results. |
| `term` | The search term or prefix evaluated in the request. |

### Notes

- The 'term' parameter requires at least one non-whitespace character.
- If no matching companies are found for the search term, the 'employers' array returns empty.
- Resolved employer IDs can be used to scope job queries in [glassdoor/search-jobs](/apis/glassdoor/search-jobs).
- Data comes from Glassdoor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-employers.json`](../../../catalog/models/glassdoor/suggest-employers.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-employers
