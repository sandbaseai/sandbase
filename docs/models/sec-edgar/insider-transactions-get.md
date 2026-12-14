# SEC EDGAR Insider Transactions Get API: pricing, parameters and code examples

`sec-edgar/insider-transactions-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read one filing's complete structured content, footnotes included, after insider_transactions_list.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/insider-transactions-get", "accession_number": "0001213900-26-105429", "quarter": "2026q3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/insider-transactions-get', {'accession_number': '0001213900-26-105429', 'quarter': '2026q3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/insider-transactions-get", {
  "accession_number": "0001213900-26-105429",
  "quarter": "2026q3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/insider-transactions-get", sandbase.Params{
	"accession_number": "0001213900-26-105429",
	"quarter": "2026q3",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/insider-transactions-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `quarter` | string | yes | Quarter of the filing date (2026q3). Pattern: ^[0-9]{4}[qQ][1-4]$.  |
| `accession_number` | string | yes | EDGAR accession number with dashes (0001213900-26-105429). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This endpoint retrieves the complete structured content of an insider filing (Form 3, 4, or 5) by accession number from a quarterly dataset. It returns the filing submission record alongside all related entries across reporting owners, derivative and non-derivative transactions, holdings, signatures, and footnotes. Callers must supply the accession number and the quarter corresponding to the filing date.

### Use cases

- Inspect the full details of non-derivative stock sales and acquisitions associated with an insider filing.
- Map multiple reporting owners and their legal relationships to an issuer for a single submission.
- Retrieve the raw signature names and execution dates confirming authorized insider filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/insider-transactions-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession_number": "0001213900-26-105429", "quarter": "2026q3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | Yes | EDGAR accession number with dashes (0001213900-26-105429). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `quarter` | string | Yes | Quarter of the filing date (2026q3). Pattern: ^[0-9]{4}[qQ][1-4]$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accession_number": "0001213900-26-105429",
  "content_hash": "a4e6a681cfcfa43a3d9e4ca9cfec1fd26a59d0a01eac7e9f7b5a0122092c90f3",
  "file_url": "https://www.sec.gov/files/datastandardsinnovation/data/insider-transactions-data-sets/2026q3_form345.zip",
  "observed_at_ms": 1797128956455,
  "publication_id": "2026q3/2026-10-07T15:48:02Z/8660776",
  "published_at": "2026-10-07T15:48:02Z",
  "quarter": "2026q3",
  "record": {
    "ACCESSION_NUMBER": "0001213900-26-105429",
    "AFF10B5ONE": "1",
    "DATE_OF_ORIG_SUB": null,
    "DOCUMENT_TYPE": "4",
    "FILING_DATE": "30-SEP-2026",
    "FORM3_HOLDINGS_REPORTED": null,
    "FORM4_TRANS_REPORTED": null,
    "ISSUERCIK": "0002111846",
    "ISSUERNAME": "Game Your Game Inc.",
    "ISSUERTRADINGSYMBOL": "GYGY",
    "NOT_SUBJECT_SEC16": "0",
    "NO_SECURITIES_OWNED": null,
    "PERIOD_OF_REPORT": "28-SEP-2026",
    "REMARKS": null,
    "filing_date_iso": "2026-09-30",
    "period_of_report_iso": "2026-09-28",
    "publication_id": "2026q3/2026-10-07T15:48:02Z/8660776",
    "retrieved_at": "2026-12-13T02:29:16Z",
    "source_record_id": "0001213900-26-105429",
    "source_url": "https://www.sec.gov/Archives/edgar/data/2111846/000121390026105429/"
  },
  "row_count": 9,
  "source_url": "https://www.sec.gov/Archives/edgar/data/2111846/000121390026105429/",
  "tables": {
    "DERIV_HOLDING": [],
    "DERIV_TRANS": [],
    "FOOTNOTES": [
      {
        "ACCESSION_NUMBER": "0001213900-26-105429",
        "FOOTNOTE_ID": "F1",
        "FOOTNOTE_TXT": "Represents shares of common stock sold pursuant to a 10b5-1 plan adopted by the reporting person on August 27, 2026."
      }
    ],
    "NONDERIV_HOLDING": [],
    "NONDERIV_TRANS": [
      {
        "ACCESSION_NUMBER": "0001213900-26-105429",
        "DEEMED_EXECUTION_DATE": null,
        "DEEMED_EXECUTION_DATE_FN": null,
        "DIRECT_INDIRECT_OWNERSHIP": "D",
        "DIRECT_INDIRECT_OWNERSHIP_FN": null,
        "EQUITY_SWAP_INVOLVED": "0",
        "EQUITY_SWAP_TRANS_CD_FN": "F1",
        "NATURE_OF_OWNERSHIP": null,
        "NATURE_OF_OWNERSHIP_FN": null,
        "NONDERIV_TRANS_SK": "9078292",
        "SECURITY_TITLE": "Common Stock",
        "SECURITY_TITLE_FN": null,
        "SHRS_OWND_FOLWNG_TRANS": "4384095.0",
        "SHRS_OWND_FOLWNG_TRANS_FN": "F3",
        "TRANS_ACQUIRED_DISP_CD": "D",
        "TRANS_ACQUIRED_DISP_CD_FN": null,
        "TRANS_CODE": "S",
        "TRANS_DATE": "28-SEP-2026",
        "TRANS_DATE_FN": null,
        "TRANS_FORM_TYPE": "4",
        "TRANS_PRICEPERSHARE": "1.15",
        "TRANS_PRICEPERSHARE_FN": "F2",
        "TRANS_SHARES": "4012678.0",
        "TRANS_SHARES_FN": "F1",
        "TRANS_TIMELINESS": null,
        "TRANS_TIMELINESS_FN": null,
        "VALU_OWND_FOLWNG_TRANS": null,
        "VALU_OWND_FOLWNG_TRANS_FN": null
      }
    ],
    "OWNER_SIGNATURE": [
      {
        "ACCESSION_NUMBER": "0001213900-26-105429",
        "OWNERSIGNATUREDATE": "30-SEP-2026",
        "OWNERSIGNATURENAME": "/s/ Nadir Ali"
      }
    ],
    "REPORTINGOWNER": [
      {
        "ACCESSION_NUMBER": "0001213900-26-105429",
        "FILE_NUMBER": "001-43419",
        "RPTOWNERCIK": "0001604405",
        "RPTOWNERNAME": "ALI NADIR",
        "RPTOWNER_CITY": "PALO ALTO",
        "RPTOWNER_RELATIONSHIP": "TenPercentOwner",
        "RPTOWNER_STATE": "CA",
        "RPTOWNER_STATE_DESC": null,
        "RPTOWNER_STREET1": "405 WAVERLEY STREET",
        "RPTOWNER_STREET2": null,
        "RPTOWNER_TITLE": null,
        "RPTOWNER_TXT": null,
        "RPTOWNER_ZIPCODE": "94301"
      }
    ],
    "SUBMISSION": [
      {
        "ACCESSION_NUMBER": "0001213900-26-105429",
        "AFF10B5ONE": "1",
        "DATE_OF_ORIG_SUB": null,
        "DOCUMENT_TYPE": "4",
        "FILING_DATE": "30-SEP-2026",
        "FORM3_HOLDINGS_REPORTED": null,
        "FORM4_TRANS_REPORTED": null,
        "ISSUERCIK": "0002111846",
        "ISSUERNAME": "Game Your Game Inc.",
        "ISSUERTRADINGSYMBOL": "GYGY",
        "NOT_SUBJECT_SEC16": "0",
        "NO_SECURITIES_OWNED": null,
        "PERIOD_OF_REPORT": "28-SEP-2026",
        "REMARKS": null
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `accession_number` | The unique SEC EDGAR accession number identifying the filing in 0000000000-00-000000 format. |
| `quarter` | The calendar year and quarter corresponding to the filing date, formatted as YYYYqN. |
| `record.ISSUERNAME` | The legal business name of the issuer whose securities are being reported. |
| `record.ISSUERTRADINGSYMBOL` | The stock ticker symbol associated with the issuer. |
| `row_count` | The total number of combined data rows extracted across all underlying filing tables. |
| `tables.REPORTINGOWNER[].RPTOWNERNAME` | The full legal name of the reporting insider or institutional owner. |
| `tables.NONDERIV_TRANS[].TRANS_SHARES` | The number of non-derivative securities involved in the reported transaction. |
| `tables.FOOTNOTES[].FOOTNOTE_TXT` | The full text explanation corresponding to a footnote identifier on a transaction or holding field. |
| `tables.OWNER_SIGNATURE[].OWNERSIGNATURENAME` | The signature string or power of attorney acknowledgment recorded on the submission. |

### Notes

- The accession_number must match the regex pattern ^[0-9]{10}-[0-9]{2}-[0-9]{6}$ and quarter must match ^[0-9]{4}[qQ][1-4]$.
- The quarter parameter must match the filing's FILING_DATE quarter; if the accession number is absent from that quarter's submission dataset, a not found error is returned.
- Footnote cross-references appear as footnote IDs (such as F1 or F2) in transaction column suffix keys like TRANS_SHARES_FN.
- Use [sec-edgar/insider-transactions-list](/apis/sec-edgar/insider-transactions-list) to discover accession numbers and filing dates before fetching detailed records.
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/insider-transactions-get.json`](../../../catalog/models/sec-edgar/insider-transactions-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/insider-transactions-get
