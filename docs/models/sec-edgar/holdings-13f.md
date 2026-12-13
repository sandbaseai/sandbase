# SEC EDGAR Holdings 13F API: pricing, parameters and code examples

`sec-edgar/holdings-13f` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer, class, CUSIP, value, shares or principal, put/call, discretion, voting authority).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/holdings-13f"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/holdings-13f', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/holdings-13f", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/holdings-13f", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/holdings-13f` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `report_date` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `accession_number` | string |  | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |
| `include_amendments` | boolean |  | Include amendments.  |

## Details

This API retrieves Form 13F-HR institutional investment manager holdings from SEC EDGAR XML tables, providing position-level data including issuer name, share class, CUSIP, position value, share counts, and voting authority. Filers are identified using an SEC Central Index Key (CIK), exchange ticker, or entity name. By default, it returns positions from the manager's most recent 13F-HR filing, but specific quarters or filings can be targeted using a report date or accession number.

### Use cases

- Track quarterly equity portfolio adjustments and position sizes of institutional investment managers.
- Monitor institutional holdings and voting discretion for specific securities via their CUSIP.
- Inspect disclosed put and call option holdings held by institutional funds.
- Retrieve historical quarter-end portfolio snapshots using specific report dates or accession numbers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/holdings-13f" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | No | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `include_amendments` | boolean | No | Include amendments. |
| `limit` | number | No | Limit. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `offset` | number | No | Offset. |
| `report_date` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f79cb15a496d4647e703af3065e88d75c1bfce29b74d40aebcb6a535c275067d",
      "capability": "filings/holdings_13f",
      "error": {
        "code": "not_found",
        "message": "CIK 0000320193 has no 13F-HR filing; it may not be an institutional investment manager",
        "status": 404
      },
      "feedbackRef": "alkDxh2GAt7",
      "feedbackToken": "v1.WyJmNzljYjE1YTQ5NmQ0NjQ3ZTcwM2FmMzA2NWU4OGQ3NWMxYmZjZTI5Yjc0ZDQwYWViY2I2YTUzNWMyNzUwNjdkIiwic2VjLWdvdiIsImZpbGluZ3MvaG9sZGluZ3NfMTNmIiwxNzk3MTI4OTU1XQ.u1d...",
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
      "providerRequestId": "c4311193-e189-4fb5-910e-38b46b2c76a3",
      "workflowRunId": "c4311193-e189-4fb5-910e-38b46b2c76a3"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution metadata, provider information, and query results or error details. |
| `alexandria[].alexandriaId` | Unique tracking string identifying the individual execution record. |
| `alexandria[].capability` | The specific capability executed, such as filings/holdings_13f. |
| `alexandria[].error.code` | Machine-readable error identifier indicating why a request failed, such as not_found. |
| `alexandria[].error.message` | Text explanation describing why data could not be returned for the specified identifier. |
| `alexandria[].error.status` | Numeric HTTP-equivalent status code for the operation outcome. |
| `alexandria[].provider` | Identifier of the underlying provider used to satisfy the query. |
| `alexandria[].providerRequestId` | Identifier assigned to trace the request within the provider's system. |

### Notes

- Targets can be selected using `cik`, `ticker`, or `name`. Entities that do not file Form 13F-HR (such as non-institutional corporations) return a 404 error with the `not_found` error code.
- Reported position values use whole US dollars for filings submitted on or after 2023-01-03, and thousands of US dollars for filings submitted prior to that date.
- Results can be paginated using `limit` and `offset`, or isolated to a single filing using `accession_number` (formatted as `##########-##-######`) or `report_date` (formatted as `YYYY-MM-DD`).
- To find accession numbers or inspect non-13F filings for an entity, query [sec-edgar/filings](/apis/sec-edgar/filings).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/holdings-13f.json`](../../../catalog/models/sec-edgar/holdings-13f.json) · Store page: https://www.sandbase.ai/model/sec-edgar/holdings-13f
