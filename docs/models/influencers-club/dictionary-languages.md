# Influencers.club Dictionary Languages API: pricing, parameters and code examples

`influencers-club/dictionary-languages` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Languages.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-languages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-languages', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-languages", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-languages", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-languages` with the body above minus `model`.

## Details

This API returns a reference list of supported languages and their corresponding two-letter abbreviations. It requires no path parameters, query parameters, or request body payload. The returned dictionary is used to look up valid language codes for influencer discovery filters.

### Use cases

- Populate language selection dropdowns in influencer discovery interfaces.
- Validate two-letter language codes before submitting creator search requests.
- Map language abbreviations to full display names in campaign reporting dashboards.
- Standardize language classification values across creator data pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-languages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "abbreviation": "en",
    "language": "English"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Top-level array containing supported language dictionary entries. |
| `[].abbreviation` | Two-letter language abbreviation code, such as 'en', 'es', or 'de'. |
| `[].language` | Full English display name of the language, such as 'English', 'Spanish', or 'German'. |

### Notes

- No parameters or request body are required; an empty JSON object `{}` can be passed.
- The endpoint returns the full list in a single flat array without pagination wrappers or metadata.
- For other taxonomy dictionaries, see [influencers-club/dictionary-locations](/apis/influencers-club/dictionary-locations) and [influencers-club/dictionary-yt-topics](/apis/influencers-club/dictionary-yt-topics).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-languages.json`](../../../catalog/models/influencers-club/dictionary-languages.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-languages
