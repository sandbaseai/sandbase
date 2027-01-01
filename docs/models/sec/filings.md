# SEC EDGAR Filings API (sec/filings): pricing, parameters and code examples

`sec/filings` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sec-edgar.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sec%2Ffilings#inspect)

**Price:** variable (reference: $0.00132) · **Modes:** sync

List a public company's SEC EDGAR filings - form type, filing date, accession number, and document links - by ticker, company name, or CIK, with optional form-type and date filters.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00132**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sec%2Ffilings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sec%2Ffilings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec/filings", "limit": 3, "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec/filings', {'limit': 3, 'ticker': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sec/filings", {
  "limit": 3,
  "ticker": "AAPL"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "sec/filings", sandbase.Params{
		"limit": 3,
		"ticker": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sec/filings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `form` | string |  | Filter filings by SEC form type (e.g. 10-K, 10-Q, 8-K, 4, DEF 14A, S-1, 13F-HR); omit for all forms.  |
| `limit` | integer |  | Maximum number of filings to return (1-25, default 25). You are billed per result returned, so a lower limit costs less. range 1–25 |
| `dateTo` | string |  | Only return filings filed on or before this date, in YYYY-MM-DD format (e.g. 2026-06-01).  |
| `ticker` | string |  | Company stock ticker symbol, e.g. AAPL, MSFT, or TSLA. Provide either ticker or companyName; ticker is the more precise lookup.  |
| `dateFrom` | string |  | Only return filings filed on or after this date, in YYYY-MM-DD format (e.g. 2025-01-01).  |
| `companyName` | string |  | Company name to search for (partial match supported, e.g. 'Tesla' or 'Berkshire'). Use this when you do not have the ticker symbol. If both ticker and companyName are given, ticker takes precedence.  |

## Details

List a public company's SEC EDGAR filings - form type, filing date, accession number, and document links - by ticker, company name, or CIK, with optional form-type and date filters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "sec/filings", "limit": 3, "ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`. Lookups that find nothing fail with a not-found error.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `companyName` | string | No | Company name to search for (partial match supported, e.g. 'Tesla' or 'Berkshire'). Use this when you do not have the ticker symbol. If both ticker and companyName are given, ticker takes precedence. |
| `dateFrom` | string | No | Only return filings filed on or after this date, in YYYY-MM-DD format (e.g. 2025-01-01). |
| `dateTo` | string | No | Only return filings filed on or before this date, in YYYY-MM-DD format (e.g. 2026-06-01). |
| `form` | string | No | Filter filings by SEC form type (e.g. 10-K, 10-Q, 8-K, 4, DEF 14A, S-1, 13F-HR); omit for all forms. |
| `limit` | integer | No | Maximum number of filings to return (1-25, default 25). You are billed per result returned, so a lower limit costs less. |
| `ticker` | string | No | Company stock ticker symbol, e.g. AAPL, MSFT, or TSLA. Provide either ticker or companyName; ticker is the more precise lookup. |

### Pricing

Billed at the actual cost of each call: about $0.00044 per result returned, up to $0.0132 per request (about $0.00132 for the request above). A call can cost more when the first data source fails and another one answers. Failed calls and lookups that find nothing are not charged.

---
Machine-readable: [`catalog/models/sec/filings.json`](../../../catalog/models/sec/filings.json) · Store page: https://www.sandbase.ai/model/sec/filings
