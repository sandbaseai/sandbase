# SEC EDGAR Filing API: pricing, parameters and code examples

`sec-edgar/filing` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing folder with size and direct URL (primary document, exhibits, XBRL instance, full submission text).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/filing", "accession_number": "0001140361-26-047716"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/filing', {'accession_number': '0001140361-26-047716'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/filing", {
  "accession_number": "0001140361-26-047716"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/filing", sandbase.Params{
	"accession_number": "0001140361-26-047716",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/filing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `accession_number` | string | yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing folder with size and direct URL (primary document, exhibits, XBRL instance, full submission text).

### When to use

One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing folder with size and direct URL (primary document, exhibits, XBRL instance, full submission text).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/filing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession_number": "0001140361-26-047716", "cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | Yes | Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accession_number": "0001140361-26-047716",
  "company": {
    "cik": "0000320193",
    "name": "Apple Inc.",
    "tickers": [
      "AAPL"
    ]
  },
  "document_count": 4,
  "documents": [
    {
      "last_modified": "2026-12-10 18:30:25",
      "name": "0001140361-26-047716-index-headers.html",
      "size_bytes": null,
      "url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index-headers.html"
    }
  ],
  "filing": {
    "acceptance_datetime": "2026-12-10T23:30:25.000Z",
    "accession_number": "0001140361-26-047716",
    "act": null,
    "cik": "0000320193",
    "file_number": null,
    "filing_date": "2026-12-10",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
    "film_number": null,
    "form": "4",
    "is_inline_xbrl": false,
    "is_xbrl": false,
    "items": [],
    "primary_document": "xslF345X06/form4.xml",
    "primary_document_description": "FORM 4",
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/xslF345X06/form4.xml",
    "report_date": "2026-12-08",
    "size_bytes": 4822,
    "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm"
  },
  "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
  "observed_at_ms": 1797128952594,
  "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm"
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/filing.json`](../../../catalog/models/sec-edgar/filing.json) · Store page: https://www.sandbase.ai/model/sec-edgar/filing
