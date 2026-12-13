# EUR-Lex Tenders Tender API: pricing, parameters and code examples

`eur-lex/tenders-tender` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One TED procurement notice by publication number (e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/tenders-tender", "publication_number": "635909-2026"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/tenders-tender', {'publication_number': '635909-2026'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/tenders-tender", {
  "publication_number": "635909-2026"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/tenders-tender", sandbase.Params{
	"publication_number": "635909-2026",
})
```

Same call via the path form: `POST /v1/api/eur-lex/tenders-tender` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `publication_number` | string | yes | TED publication number, number-year. Pattern: ^[0-9]{1,8}-[0-9]{4}$.  |

## Details

One TED procurement notice by publication number (e.g. 533475-2026): title and description, buyer, dates, tender deadline, procedure, CPV codes, estimated/total value, lots, winners (for awards), document and submission URLs, and TED HTML/PDF/XML links.

### When to use

One TED procurement notice by publication number (e.g. 533475-2026): title and description, buyer, dates, tender deadline, procedure, CPV codes, estimated/total value, lots, winners (for awards), document and submission URLs, and TED HTML/PDF/XML links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/tenders-tender" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publication_number": "635909-2026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publication_number` | string | Yes | TED publication number, number-year. Pattern: ^[0-9]{1,8}-[0-9]{4}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "30f022bac850846e6ed6b72deaa8c0c37106573ef59556149edb12ce2a092ef1",
      "capability": "tenders/tender",
      "error": {
        "code": "not_found",
        "message": "TED has no notice with publication number 635909-2026",
        "status": 404
      },
      "feedbackRef": "aYYvMaj7hyF",
      "feedbackToken": "v1.WyIzMGYwMjJiYWM4NTA4NDZlNmVkNmI3MmRlYWE4YzBjMzcxMDY1NzNlZjU5NTU2MTQ5ZWRiMTJjZTJhMDkyZWYxIiwiZXUtaW5zdGl0dXRpb25zLWxhdy1ldXItbGV4LW9mZmljaWFsIiwidGVuZGVycy...",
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
      "provider": "eu-institutions-law-eur-lex-official",
      "providerRequestId": "4b3d952f-6f91-43b2-9469-80e49f9bbd1a",
      "workflowRunId": "4b3d952f-6f91-43b2-9469-80e49f9bbd1a"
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
Machine-readable: [`catalog/models/eur-lex/tenders-tender.json`](../../../catalog/models/eur-lex/tenders-tender.json) · Store page: https://www.sandbase.ai/model/eur-lex/tenders-tender
