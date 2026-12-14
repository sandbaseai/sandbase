# SEC EDGAR Daily Index Get API: pricing, parameters and code examples

`sec-edgar/daily-index-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Details of one accession seen in daily_index_list or daily_index_changes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

One filing by accession number: located in the filer's submissions JSON (recent, then the older overflow pages), with items, primary document, acceptance time and the documents of its archive folder. The filer CIK defaults to the accession's first ten digits, which is right for self-filed filings; pass cik when a filing agent submitted it.

### When to use

Details of one accession seen in daily_index_list or daily_index_changes.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "daily_index_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/master.20261016.idx",
  "document_count": 18,
  "documents": [
    {
      "last_modified": "2026-10-16 09:47:38",
      "name": "0001104659-26-116470-index-headers.html",
      "size_bytes": null,
      "url": "https://www.sec.gov/Archives/edgar/data/1058623/000110465926116470/0001104659-26-116470-index-headers.html"
    }
  ],
  "observed_at_ms": 1792279446223,
  "publication_id": "aa30fc9d9d450e7babe558ccabcec8bab4203c1cfd54552bbeeba2e47d6ad11b",
  "record": {
    "acceptance_datetime": "2026-10-16T17:47:38.000Z",
    "accession": "0001104659-26-116470",
    "act": "34",
    "cik": "0001058623",
    "co_filer_ciks": [],
    "company_name": "CUMULUS MEDIA INC",
    "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/1058623/0001104659-26-116470.txt",
    "file_number": "001-38108",
    "filed": "2026-10-16",
    "filing_index_url": "https://www.sec.gov/Archives/edgar/data/1058623/000110465926116470/0001104659-26-116470-index.htm",
    "form": "8-K",
    "index_file_name": "edgar/data/1058623/0001104659-26-116470.txt",
    "is_inline_xbrl": true,
    "is_xbrl": true,
    "items": [
      {
        "code": "1.01",
        "title": "Entry into a Material Definitive Agreement"
      }
    ],
    "items_source": "submissions",
    "primary_document": "tm2625433d5_8k.htm",
    "primary_document_description": "FORM 8-K",
    "primary_document_url": "https://www.sec.gov/Archives/edgar/data/1058623/000110465926116470/tm2625433d5_8k.htm",
    "publication_id": "aa30fc9d9d450e7babe558ccabcec8bab4203c1cfd54552bbeeba2e47d6ad11b",
    "report_date": "2026-10-16",
    "retrieved_at": "2026-10-17T23:24:06Z",
    "size_bytes": 646111,
    "source_record_id": "0001104659-26-116470",
    "source_url": "https://data.sec.gov/submissions/CIK0001058623.json"
  },
  "source_url": "https://data.sec.gov/submissions/CIK0001058623.json"
}
```

### Notes

- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/daily-index-get.json`](../../../catalog/models/sec-edgar/daily-index-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/daily-index-get
