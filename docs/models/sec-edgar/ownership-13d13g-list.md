# SEC EDGAR Ownership 13D13G List API: pricing, parameters and code examples

`sec-edgar/ownership-13d13g-list` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To collect every 13D/13G filed on a day; follow next_cursor until has_more is false.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/ownership-13d13g-list", "date": "2026-12-10"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-list', {'date': '2026-12-10'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-list", {
  "date": "2026-12-10"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/ownership-13d13g-list", sandbase.Params{
	"date": "2026-12-10",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Business day (YYYY-MM-DD) whose index to read. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `forms` | array |  | Subset of the eight Schedule 13D/13G form types as the index spells them. Default: all eight. SCHEDULE 13D\|13G[/A] (since 2024-12-18) are structured XML; SC 13D\|13G[/A] are legacy free text, returned as index metadata…  |
| `page_size` | number |  | Filings per page (default 20); each structured filing costs one request.  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

One page of the Schedule 13D/13G filings of one business day, from the EDGAR daily index (publication pinned by ETag), one record per accession (each filing is indexed under the filer and the subject company; both CIKs are kept in index_entities). For SCHEDULE 13D/13G[/A] filings the primary_doc.xml is fetched and parsed: issuer CIK, name and CUSIPs, class of securities, event date, and every reporting person with voting and dispositive powers, aggregate amount owned and percent of class (13D and 13G spell these tags differently; the record does not). Legacy SC 13D/13G[/A] filings carry index metadata only (structured: false). One request per structured filing, so pages are small.

### When to use

To collect every 13D/13G filed on a day; follow next_cursor until has_more is false.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-12-10"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `date` | string | Yes | Business day (YYYY-MM-DD) whose index to read. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `forms` | array<string> | No | Subset of the eight Schedule 13D/13G form types as the index spells them. Default: all eight. SCHEDULE 13D/13G[/A] (since 2024-12-18) are structured XML; SC 13D/13G[/A] are legacy free text, returned as index metadata only. |
| `page_size` | number | No | Filings per page (default 20); each structured filing costs one request. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "date": "2026-12-10",
  "file_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261210.json",
  "has_more": true,
  "next_offset": 20,
  "observed_at_ms": 1797128962383,
  "offset": 0,
  "publication_id": "5445066e9f238b64d4630b6ce41cb6a5",
  "published_at": "2026-12-11T03:08:34Z",
  "query": {
    "forms": [
      "SCHEDULE 13D"
    ],
    "page_size": 20
  },
  "records": [
    {
      "accession": "0001437749-26-039419",
      "amendment": true,
      "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/50471/0001437749-26-039419.txt",
      "cusips": [
        "784933103"
      ],
      "event_date": "2026-11-13",
      "event_date_as_filed": "11/13/2026",
      "filer_cik": "0000050471",
      "filing_date": "2026-12-10",
      "filing_folder_url": "https://www.sec.gov/Archives/edgar/data/50471/000143774926039419/",
      "form_type": "SCHEDULE 13D/A",
      "index_entities": [
        {
          "cik": "0000050471",
          "name": "ReposiTrak, Inc."
        }
      ],
      "issuer_cik": "0001004989",
      "issuer_name": "SPAR Group, Inc.",
      "primary_doc_url": "https://www.sec.gov/Archives/edgar/data/50471/000143774926039419/primary_doc.xml",
      "publication_id": "5445066e9f238b64d4630b6ce41cb6a5",
      "reporting_person_count": 1,
      "reporting_persons": [
        {
          "aggregate_amount_owned": 19368421,
          "cik": "0000050471",
          "citizenship_or_organization": "NV",
          "comment": null,
          "fund_type": "WC",
          "member_group": null,
          "name": "ReposiTrak, Inc.",
          "percent_of_class": 49.8,
          "shared_dispositive_power": 0,
          "shared_voting_power": 0,
          "sole_dispositive_power": 19368421,
          "sole_voting_power": 19368421,
          "type_of_reporting_person": "CO"
        }
      ],
      "retrieved_at": "2026-12-13T02:29:18Z",
      "rules": [],
      "schedule": "13D",
      "schema_version": "X0202",
      "security_class_title": "Common Shares, par value $0.01 per share",
      "source_record_id": "0001437749-26-039419",
      "source_url": "https://www.sec.gov/Archives/edgar/data/50471/000143774926039419/primary_doc.xml",
      "structured": true,
      "structured_note": null,
      "submission_type": "SCHEDULE 13D/A"
    }
  ],
  "source_url": "https://www.sec.gov/Archives/edgar/daily-index/2026/QTR4/index.20261210.json",
  "total_records": 30
}
```

### Notes

- Data comes from SEC EDGAR through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-list.json`](../../../catalog/models/sec-edgar/ownership-13d13g-list.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-list
