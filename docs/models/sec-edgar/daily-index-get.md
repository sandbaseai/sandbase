# SEC EDGAR Daily Index Get API: pricing, parameters and code examples

`sec-edgar/daily-index-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Details of one accession seen in daily_index_list or daily_index_changes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/daily-index-get", "accession": "0001620564-26-000012"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/daily-index-get', {'accession': '0001620564-26-000012'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/daily-index-get", {
  "accession": "0001620564-26-000012"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/daily-index-get", sandbase.Params{
	"accession": "0001620564-26-000012",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/daily-index-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | A filer CIK of the filing. Default: the accession's first ten digits.  |
| `accession` | string | yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This API retrieves metadata, filing items, primary document paths, acceptance timestamps, and directory documents for a specific SEC EDGAR filing. It requires a 20-character accession number and accepts an optional filer CIK. When a submission is processed by a third-party filing agent, passing the target company's CIK is required.

### Use cases

- Looking up primary document details for an accession number found in daily index feeds.
- Accessing the full archive document list and acceptance time of a specific SEC submission.
- Retrieving item codes and submission metadata for filings made through third-party filing agents.
- Inspecting historical filings located in a company's submission overflow index.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/daily-index-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession": "0001620564-26-000012", "cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession` | string | Yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | A filer CIK of the filing. Default: the accession's first ten digits. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f36b99787d83def5299b66b984b55664b92bf8117537bb0943bddeff27e87c43",
      "capability": "filings/daily_index_get",
      "error": {
        "code": "not_found",
        "message": "accession 0001620564-26-000012 is not among CIK 0000320193's filings; pass the filer's `cik` when the accession prefix is a filing agent",
        "status": 404
      },
      "feedbackRef": "aVYNOi80pP3",
      "feedbackToken": "v1.WyJmMzZiOTk3ODdkODNkZWY1Mjk5YjY2Yjk4NGI1NTY2NGI5MmJmODExNzUzN2JiMDk0M2JkZGVmZjI3ZTg3YzQzIiwic2VjLWdvdiIsImZpbGluZ3MvZGFpbHlfaW5kZXhfZ2V0IiwxNzk3MTI4OTQ4XQ...",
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
      "providerRequestId": "03117231-d201-421c-b191-ff51c98e9168",
      "workflowRunId": "03117231-d201-421c-b191-ff51c98e9168"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution outputs and status reports for the filing query. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the internal execution record. |
| `alexandria[].capability` | The specific capability name invoked, here filings/daily_index_get. |
| `alexandria[].provider` | The upstream data source identifier, such as sec-gov. |
| `alexandria[].providerRequestId` | UUID representing the unique upstream request transaction. |
| `alexandria[].error.code` | Machine-readable error code string, such as not_found. |
| `alexandria[].error.message` | Plain English explanation of why the accession could not be matched with the specified CIK. |
| `alexandria[].error.status` | Standard HTTP-style integer status code representing the error state. |

### Notes

- The accession parameter requires an exact 20-character format matching the pattern ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.
- By default, the filer CIK is inferred from the first ten digits of the accession number; supply cik explicitly when the filing was submitted by an agent.
- Typically used to expand accession identifiers retrieved from [SEC EDGAR Daily Index List](/apis/sec-edgar/daily-index-list) or [SEC EDGAR Daily Index Changes](/apis/sec-edgar/daily-index-changes).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-get.json`](../../../catalog/models/sec-edgar/daily-index-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-get
