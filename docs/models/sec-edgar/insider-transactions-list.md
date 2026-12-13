# SEC EDGAR Insider Transactions List API: pricing, parameters and code examples

`sec-edgar/insider-transactions-list` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To collect every insider transaction of a quarter in order, or to dump one raw table (DERIV_TRANS, NONDERIV_HOLDING, FOOTNOTES ...).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/insider-transactions-list", "quarter": "2026q3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/insider-transactions-list', {'quarter': '2026q3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/insider-transactions-list", {
  "quarter": "2026q3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/insider-transactions-list", sandbase.Params{
	"quarter": "2026q3",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/insider-transactions-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `table` | string |  | Default `transactions` (the joined NONDERIV_TRANS view).  |
| `quarter` | string | yes | Quarter label as in the file name (2026q3); see insider_transactions_status for the quarters available. Pattern: ^[0-9]{4}[qQ][1-4]$.  |
| `page_size` | number |  | Rows per page (default 100).  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

One page of a quarterly insider transactions data set, pinned to the ZIP's publication (quarter/Last-Modified/Content-Length; each page re-downloads the ZIP and fails with publication_changed when it was re-posted). Default table `transactions`: every NONDERIV_TRANS row (open-market and other non-derivative transactions) joined on ACCESSION_NUMBER with its SUBMISSION (issuer CIK, name, ticker, filing date, document type) and REPORTINGOWNER rows (owner CIK, name, relationship, title). Any of the eight raw tables can be listed instead, columns as published. Dates stay DD-MON-YYYY with ISO companions; TRANS_SHARES, TRANS_PRICEPERSHARE and SHRS_OWND_FOLWNG_TRANS are numbers.

### When to use

To collect every insider transaction of a quarter in order, or to dump one raw table (DERIV_TRANS, NONDERIV_HOLDING, FOOTNOTES ...).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/insider-transactions-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"quarter": "2026q3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `page_size` | number | No | Rows per page (default 100). |
| `quarter` | string | Yes | Quarter label as in the file name (2026q3); see insider_transactions_status for the quarters available. Pattern: ^[0-9]{4}[qQ][1-4]$. |
| `table` | string | No | Default `transactions` (the joined NONDERIV_TRANS view). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_hash": "a4e6a681cfcfa43a3d9e4ca9cfec1fd26a59d0a01eac7e9f7b5a0122092c90f3",
  "count": 100,
  "file_url": "https://www.sec.gov/files/datastandardsinnovation/data/insider-transactions-data-sets/2026q3_form345.zip",
  "has_more": true,
  "next_offset": 100,
  "observed_at_ms": 1797128956329,
  "offset": 0,
  "publication_id": "2026q3/2026-10-07T15:48:02Z/8660776",
  "published_at": "2026-10-07T15:48:02Z",
  "quarter": "2026q3",
  "records": [
    {
      "ACCESSION_NUMBER": "0001213900-26-105429",
      "DEEMED_EXECUTION_DATE": null,
      "DEEMED_EXECUTION_DATE_FN": null,
      "DIRECT_INDIRECT_OWNERSHIP": "D",
      "DIRECT_INDIRECT_OWNERSHIP_FN": null,
      "DOCUMENT_TYPE": "4",
      "EQUITY_SWAP_INVOLVED": "0",
      "EQUITY_SWAP_TRANS_CD_FN": "F1",
      "FILING_DATE": "30-SEP-2026",
      "ISSUERCIK": "0002111846",
      "ISSUERNAME": "Game Your Game Inc.",
      "ISSUERTRADINGSYMBOL": "GYGY",
      "NATURE_OF_OWNERSHIP": null,
      "NATURE_OF_OWNERSHIP_FN": null,
      "NONDERIV_TRANS_SK": "9078292",
      "PERIOD_OF_REPORT": "28-SEP-2026",
      "RPTOWNERCIK": "0001604405",
      "RPTOWNERNAME": "ALI NADIR",
      "RPTOWNER_RELATIONSHIP": "TenPercentOwner",
      "RPTOWNER_TITLE": null,
      "RPTOWNER_TXT": null,
      "SECURITY_TITLE": "Common Stock",
      "SECURITY_TITLE_FN": null,
      "SHRS_OWND_FOLWNG_TRANS": 4384095,
      "SHRS_OWND_FOLWNG_TRANS_FN": "F3",
      "TRANS_ACQUIRED_DISP_CD": "D",
      "TRANS_ACQUIRED_DISP_CD_FN": null,
      "TRANS_CODE": "S",
      "TRANS_DATE": "28-SEP-2026",
      "TRANS_DATE_FN": null,
      "TRANS_FORM_TYPE": "4",
      "TRANS_PRICEPERSHARE": 1.15,
      "TRANS_PRICEPERSHARE_FN": "F2",
      "TRANS_SHARES": 4012678,
      "TRANS_SHARES_FN": "F1",
      "TRANS_TIMELINESS": null,
      "TRANS_TIMELINESS_FN": null,
      "VALU_OWND_FOLWNG_TRANS": null,
      "VALU_OWND_FOLWNG_TRANS_FN": null,
      "filing_date_iso": "2026-09-30",
      "period_of_report_iso": "2026-09-28",
      "publication_id": "2026q3/2026-10-07T15:48:02Z/8660776",
      "reporting_owner_count": 2,
      "reporting_owners": [
        {
          "RPTOWNERCIK": "0001604405",
          "RPTOWNERNAME": "ALI NADIR",
          "RPTOWNER_RELATIONSHIP": "TenPercentOwner",
          "RPTOWNER_TITLE": null,
          "RPTOWNER_TXT": null
        }
      ],
      "retrieved_at": "2026-12-13T02:29:16Z",
      "source_record_id": "0001213900-26-105429:9078292",
      "source_url": "https://www.sec.gov/Archives/edgar/data/2111846/000121390026105429/",
      "submission_found": true,
      "trans_date_iso": "2026-09-28"
    }
  ],
  "size_bytes": 8660776,
  "skipped_malformed_rows": 0,
  "source_url": "https://www.sec.gov/files/datastandardsinnovation/data/insider-transactions-data-sets/2026q3_form345.zip",
  "table": "transactions",
  "total_records": 59885
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/insider-transactions-list.json`](../../../catalog/models/sec-edgar/insider-transactions-list.json) · Store page: https://www.sandbase.ai/model/sec-edgar/insider-transactions-list
