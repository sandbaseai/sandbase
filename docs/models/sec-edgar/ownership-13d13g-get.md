# SEC EDGAR Ownership 13D13G Get API: pricing, parameters and code examples

`sec-edgar/ownership-13d13g-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To read one filing's reporting persons and ownership figures when its accession is known.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/ownership-13d13g-get", "accession": "0001437749-26-039419"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-get', {'accession': '0001437749-26-039419'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-get", {
  "accession": "0001437749-26-039419"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/ownership-13d13g-get", sandbase.Params{
	"accession": "0001437749-26-039419",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | A filer's or the subject company's CIK. Default: the accession's first ten digits, which is the filer for self-filed schedules but a filing agent for others (pass cik then).  |
| `accession` | string | yes | EDGAR accession number with dashes (0000059478-26-000095). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This API retrieves a single SEC Schedule 13D or 13G beneficial ownership filing by accession number and parses its primary XML document. It extracts reporting persons and share ownership details for modern structured filings, or base metadata for legacy text submissions. Requests require an EDGAR accession number and an optional Central Index Key (CIK) identifying the filer or subject company.

### Use cases

- Extracting beneficial ownership percentages and voting power reported by a major shareholder in a specific 13D filing.
- Auditing amendments (13D/A or 13G/A) to track changes in institutional stakes over time.
- Retrieving the identity, citizenship, and address of reporting persons associated with a target accession number.
- Checking whether a specific ownership disclosure is available as structured XML or legacy text metadata.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession": "0001437749-26-039419", "cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession` | string | Yes | EDGAR accession number with dashes (0000059478-26-000095). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | A filer's or the subject company's CIK. Default: the accession's first ten digits, which is the filer for self-filed schedules but a filing agent for others (pass cik then). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d1594f8c71d03f2e59e4107d479eaeecda82d7348898303726fbd55140d314ed",
      "capability": "filings/ownership_13d13g_get",
      "error": {
        "code": "not_found",
        "message": "accession 0001437749-26-039419 is not among CIK 0000320193's filings; pass a filer's or the subject company's `cik`",
        "status": 404
      },
      "feedbackRef": "apo11xePV5S",
      "feedbackToken": "v1.WyJkMTU5NGY4YzcxZDAzZjJlNTllNDEwN2Q0NzllYWVlY2RhODJkNzM0ODg5ODMwMzcyNmZiZDU1MTQwZDMxNGVkIiwic2VjLWdvdiIsImZpbGluZ3Mvb3duZXJzaGlwXzEzZDEzZ19nZXQiLDE3OTcxMj...",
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
      "provider": "sec-gov",
      "providerRequestId": "157e7b98-bbbc-4e5c-8352-64ec20d258b1",
      "workflowRunId": "157e7b98-bbbc-4e5c-8352-64ec20d258b1"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | The unique identifier generated for this request execution. |
| `alexandria[].capability` | The name of the endpoint capability that processed the request, such as filings/ownership_13d13g_get. |
| `alexandria[].error.code` | Machine-readable error string indicating the failure reason, such as not_found. |
| `alexandria[].error.message` | Human-readable description explaining why the filing could not be retrieved with the provided parameters. |
| `alexandria[].error.status` | Standard HTTP error status code representing the outcome, such as 404. |
| `alexandria[].feedbackRef` | Short tracking reference string associated with the operation feedback token. |
| `alexandria[].provider` | The underlying system or agency providing the filing data, such as sec-gov. |
| `alexandria[].providerRequestId` | The UUID assigned to track the downstream request sent to the data provider. |
| `alexandria[].workflowRunId` | The execution identifier for the internal query workflow run. |

### Notes

- The accession parameter requires a standard 20-character EDGAR accession string formatted with hyphens (pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$).
- If the filing was submitted through a third-party filing agent rather than self-filed, you must supply the subject company or filer CIK explicitly; otherwise, the lookup defaults to the first 10 digits of the accession.
- If you need to discover accession numbers for a specific entity first, use [sec-edgar/ownership-13d13g-list](/apis/sec-edgar/ownership-13d13g-list).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-get.json`](../../../catalog/models/sec-edgar/ownership-13d13g-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-get
