# Fiscal.ai Filings List API: pricing, parameters and code examples

`fiscal-ai/filings-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to find out what exists and when it was filed, and to get the document links.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/filings-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/filings-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/filings-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/filings-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/filings-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

This endpoint retrieves a company's historical regulatory and corporate filings spanning the last 20 years, including annual reports, quarterly reports, earnings press releases, and registration statements. Requests require a company identifier such as `fscl`, `companyKey`, `cik`, or `ticker` paired with `exchange`. The response provides filing metadata and document handoff links such as PDF URLs.

### Use cases

- Compile a 20-year chronological index of annual and interim report dates for a company.
- Retrieve external document links to download historical earnings press releases.
- Check for recent current reports or initial registration statements using an SEC CIK.
- Map corporate filing histories to internal databases using stable Fiscal.ai identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/filings-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fscl` | string | No | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls. |
| `companyKey` | string | No | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`. |
| `ticker` | string | No | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it. |
| `exchange` | string | No | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing. |
| `cusip` | string | No | CUSIP of the security. Licensed identifier. |
| `isin` | string | No | ISIN of the security. Licensed identifier. |
| `figi` | string | No | OpenFIGI identifier of the security. Licensed identifier. |
| `cik` | string | No | SEC Central Index Key. Use when a company has no ticker, or after a rename. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "e0ff0335bb021d64077681ec4599fd8e2055b6a9e1e94622017e824851b8c2a6",
      "capability": "filings/list",
      "error": {
        "code": "missing_option",
        "message": "filings/list requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "aoZzRQP8edA",
      "feedbackToken": "v1.WyJlMGZmMDMzNWJiMDIxZDY0MDc3NjgxZWM0NTk5ZmQ4ZTIwNTViNmE5ZTFlOTQ2MjIwMTdlODI0ODUxYjhjMmE2IiwiZmlzY2FsLWFpIiwiZmlsaW5ncy9saXN0IiwxNzk3MTUwNTc0XQ.qQnT4PypEnA...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response payloads or status objects returned for the query. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to this request execution. |
| `alexandria[].capability` | The capability or endpoint invoked, here `filings/list`. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request failed. |
| `alexandria[].error.message` | Human-readable description explaining missing parameters or query failures. |
| `alexandria[].error.status` | HTTP-equivalent status code for the response, such as 400. |
| `alexandria[].provider` | Data provider servicing the request, returned as `fiscal-ai`. |

### Notes

- You must pass at least one identifier among `fscl`, `companyKey`, `ticker`, `cusip`, `isin`, `figi`, or `cik`; sending an empty request returns a `missing_option` error.
- When querying with `ticker`, also supply `exchange` to avoid ambiguous matching across international markets.
- This endpoint provides metadata and external URLs (`pdfUrl`) for filings rather than raw document contents.
- To look up the primary `fscl` identifier for an entity, refer to [fiscal-ai/company-profile](/apis/fiscal-ai/company-profile) or [fiscal-ai/company-list](/apis/fiscal-ai/company-list).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/filings-list.json`](../../../catalog/models/fiscal-ai/filings-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/filings-list
