# Fiscal.ai Events Ir Events API: pricing, parameters and code examples

`fiscal-ai/events-ir-events` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Call to find what exists for a quarter before asking for any of it - the deck, the release, the report, the transcript.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/events-ir-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/events-ir-events', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/events-ir-events", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/events-ir-events", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/events-ir-events` with the body above minus `model`.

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

The resources attached to a company's earnings events, one row per resource.

### When to use

Call to find what exists for a quarter before asking for any of it - the deck, the release, the report, the transcript. Rows sharing a fiscal year and quarter are one event, so group on that pair rather than on the date.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/events-ir-events" \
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
      "alexandriaId": "9919b0fb63e64bde5e1dc67ac6a1b525c24c2f3ad28cd86d2fa375e9f80b027f",
      "capability": "events/ir-events",
      "error": {
        "code": "missing_option",
        "message": "events/ir-events requires one of fscl or companyKey or ticker or cusip or isin or figi or cik.",
        "status": 400
      },
      "feedbackRef": "amTrTVXL7TD",
      "feedbackToken": "v1.WyI5OTE5YjBmYjYzZTY0YmRlNWUxZGM2N2FjNmExYjUyNWMyNGMyZjNhZDI4Y2Q4NmQyZmEzNzVlOWY4MGIwMjdmIiwiZmlzY2FsLWFpIiwiZXZlbnRzL2lyLWV2ZW50cyIsMTc5NzE1MDU3NV0.6j998M...",
      "provider": "fiscal-ai"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/events-ir-events.json`](../../../catalog/models/fiscal-ai/events-ir-events.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/events-ir-events
