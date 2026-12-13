# EUR-Lex Law Search API: pricing, parameters and code examples

`eur-lex/law-search` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body text), optionally restricted to regulations/directives/decisions, a CELEX sector (legislation by…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted EUR-Lex search URL (https://eur-lex.europa.eu/search.html?...&text=<words>) instead of `query`; its `text` words become the title query. Saved (`qid`-only) and advanced searches are not replayable.  |
| `type` | string |  | Type.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Words that must all appear in the title.  |
| `offset` | number |  | Offset.  |
| `sector` | string |  | Sector.  |
| `year_to` | number |  | Year to.  |
| `year_from` | number |  | Year from.  |

## Details

Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body text), optionally restricted to regulations/directives/decisions, a CELEX sector (legislation by default) and a document-date year range. Returns CELEX, title, type, dates, in-force flag, ELI and EUR-Lex URL per hit, newest first, with offset pagination.

### When to use

Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body text), optionally restricted to regulations/directives/decisions, a CELEX sector (legislation by default) and a document-date year range. Returns CELEX, title, type, dates, in-force flag, ELI and EUR-Lex URL per hit, newest first, with offset pagination.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |
| `query` | string | No | Words that must all appear in the title. |
| `sector` | string | No | Sector. |
| `type` | string | No | Type. |
| `url` | string | No | Pasted EUR-Lex search URL (https://eur-lex.europa.eu/search.html?...&text=<words>) instead of `query`; its `text` words become the title query. Saved (`qid`-only) and advanced searches are not replayable. |
| `year_from` | number | No | Year from. |
| `year_to` | number | No | Year to. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "4a5890a057af8ea2875eefec87054e6c7a8c120615744c471afd300ddb4bcdf1",
      "capability": "law/search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: invalid input: give `query` (title words) or a EUR-Lex search `url`",
        "status": 400
      },
      "feedbackRef": "axqFikjqR-L",
      "feedbackToken": "v1.WyI0YTU4OTBhMDU3YWY4ZWEyODc1ZWVmZWM4NzA1NGU2YzdhOGMxMjA2MTU3NDRjNDcxYWZkMzAwZGRiNGJjZGYxIiwiZXUtaW5zdGl0dXRpb25zLWxhdy1ldXItbGV4LW9mZmljaWFsIiwibGF3L3NlYX...",
      "provider": "eu-institutions-law-eur-lex-official",
      "providerRequestId": "3aa9a0db-91db-425b-8f36-1f3222af1075",
      "workflowRunId": "3aa9a0db-91db-425b-8f36-1f3222af1075"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from EUR-Lex through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-search.json`](../../../catalog/models/eur-lex/law-search.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-search
