# Fiscal.ai Filings List API: pricing, parameters and code examples

`fiscal-ai/filings-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to find out what exists and when it was filed, and to get the document links.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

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

Returns a company's regulatory filings and earnings press releases submitted over the past 20 years. Accepts company identifiers including `companyKey`, `fscl`, ticker with exchange, CIK, or standard security codes like ISIN and CUSIP. Each record lists filing metadata along with direct links to the source document and a PDF handoff URL.

### Use cases

- Locate the original SEC source URLs for periodic reports like 10-K and 10-Q filings.
- Monitor recent current report (8-K) submissions to track corporate announcements.
- Map specific fiscal periods and reporting dates to regulatory accession filing identifiers.
- Collect external PDF download links to hand off to a document viewer or ingestion pipeline.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/filings-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companyKey": "NASDAQ_AAPL"}'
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
[
  {
    "documentType": "Current Report",
    "filingDate": "2026-11-09",
    "filingId": "0001140361-26-042798",
    "pdfUrl": "https://api.fiscal.ai/v1/filing/0001140361-26-042798/pdf?companyKey=NASDAQ_AAPL",
    "secFormType": "8-K",
    "sourceUrl": "https://www.sec.gov/Archives/edgar/data/320193/000114036126042798/ef20085077_8k.htm"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].documentType` | The normalized category of the filing, such as 'Annual Report' or 'Current Report'. |
| `[].filingDate` | The date the document was accepted and submitted, formatted as YYYY-MM-DD. |
| `[].filingId` | The unique regulatory accession number or identifier for the submission. |
| `[].pdfUrl` | A URL redirecting to or serving the PDF representation of the filing. |
| `[].secFormType` | The regulatory form code, such as '10-K' or '8-K'. |
| `[].sourceUrl` | The direct web link to the filing document hosted on the regulatory source repository. |
| `[].fiscalQuarter` | The fiscal quarter associated with the report, expressed as an integer from 1 to 4 when applicable. |
| `[].fiscalYear` | The four-digit fiscal year covered by the report. |
| `[].reportDate` | The balance sheet or period-end closing date covered by the filing, formatted as YYYY-MM-DD. |

### Notes

- Only one company identifier is required, but `fscl` is recommended across calls as it persists through ticker changes and relistings.
- If providing a `ticker`, you must also pass the matching `exchange` code or MIC to avoid ambiguous lookups.
- The API returns an index of filing records and URLs; raw document content or bytes are not returned directly in the response payload.
- To look up valid identifiers before querying filings, use [fiscal-ai/company-profile](/apis/fiscal-ai/company-profile).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/filings-list.json`](../../../catalog/models/fiscal-ai/filings-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/filings-list
