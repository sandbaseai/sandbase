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

This API retrieves a single Tenders Electronic Daily (TED) public procurement notice using its publication number. It provides notice details such as titles, buyer information, deadlines, CPV codes, procedure values, lot structures, and links to full notice files. You can discover valid notice identifiers across European tenders using the related [eur-lex/tenders-tenders](/apis/eur-lex/tenders-tenders) search endpoint.

### Use cases

- Fetch complete tender specifications and submission deadlines for a known TED notice ID.
- Retrieve contract award details, lot splits, and winning suppliers for market intelligence.
- Access direct links to procurement documentation, official PDFs, and XML source files.
- Track estimated and total contract values across public sector opportunities.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing the execution result, metadata, and status for the requested capability. |
| `alexandria[].alexandriaId` | A unique internal identifier string for this execution record. |
| `alexandria[].capability` | The name of the API operation that was executed, such as 'tenders/tender'. |
| `alexandria[].error.code` | The error category string, such as 'not_found' when the notice does not exist. |
| `alexandria[].error.message` | A descriptive message explaining why the request failed or could not find the notice. |
| `alexandria[].error.status` | The HTTP-style status code representing the outcome, such as 404 for a missing resource. |
| `alexandria[].providerRequestId` | The unique request tracking identifier assigned to the external query. |

### Notes

- The publication_number parameter must match the regex pattern ^[0-9]{1,8}-[0-9]{4}$ (for example, '533475-2026').
- To search and identify publication numbers for active notices before looking up details, use [eur-lex/tenders-tenders](/apis/eur-lex/tenders-tenders).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/tenders-tender.json`](../../../catalog/models/eur-lex/tenders-tender.json) · Store page: https://www.sandbase.ai/model/eur-lex/tenders-tender
