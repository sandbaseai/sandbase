# SEC EDGAR Companies List API: pricing, parameters and code examples

`sec-edgar/companies-list` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Bulk collection of every listed filer's profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/companies-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/companies-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/companies-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/companies-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/companies-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik_from` | string |  | Start at the first CIK greater than or equal to this one (ignored with continuation).  |
| `page_size` | number |  | CIKs per page (default 25); one submissions request each.  |
| `continuation` | string |  | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing…  |

## Details

This API retrieves a paginated directory of SEC EDGAR corporate filers currently tracked in the exchange ticker index. Each record returns company metadata, including CIK identifiers, trading symbols, stock exchanges, SIC industry classifications, mailing and business addresses, and historical filing counts. Requests accept optional parameters for page size, a starting CIK, and a continuation cursor to advance through the list.

### Use cases

- Build a local database of all exchange-listed EDGAR filers with their primary identifiers and industry codes.
- Map company CIK numbers to their current stock ticker symbols and active exchanges.
- Identify corporate headquarters and mailing addresses across all public reporting entities.
- Audit total historical SEC submission volumes and locate paginated submission archive files for listed companies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/companies-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik_from` | string | No | Start at the first CIK greater than or equal to this one (ignored with continuation). |
| `continuation` | string | No | Opaque cursor from the previous page's meta.page.next_cursor. It pins the publication; when the source has moved on the call fails with invalid_input at /continuation (issue code publication_changed) instead of mixing versions. |
| `page_size` | number | No | CIKs per page (default 25); one submissions request each. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 25,
  "has_more": true,
  "missing_ciks": [],
  "next_offset": 25,
  "observed_at_ms": 1797128951816,
  "offset": 0,
  "publication_id": "d32a0bdcf3627b78ad54445932ff5a2c8b680877a2414e3cf34dae57a2f357f1",
  "published_at": "2026-12-08T22:22:11Z",
  "records": [
    {
      "business_address": {
        "city": "WOOD DALE",
        "state_or_country": "IL",
        "state_or_country_description": "IL",
        "street1": "1100 N WOOD DALE RD",
        "street2": null,
        "zip_code": "60191"
      },
      "category": "Large accelerated filer",
      "cik": "0000001750",
      "content_hash": "daaa38f18b4355a0941ba7b480f9f294377dcafb502a58f88c82933bab9ec299",
      "ein": "362334820",
      "entity_type": "operating",
      "exchanges": [
        "NYSE"
      ],
      "filing_count": 2374,
      "filing_files": [
        {
          "filing_count": 1363,
          "filing_from": "1994-01-13",
          "filing_to": "2014-06-02",
          "name": "CIK0000001750-submissions-001.json",
          "url": "https://data.sec.gov/submissions/CIK0000001750-submissions-001.json"
        }
      ],
      "fiscal_year_end": "0531",
      "former_names": [],
      "investor_website": null,
      "latest_filing_date": "2026-12-01",
      "lei": null,
      "listings": [
        {
          "exchange": "NYSE",
          "ticker": "AIR"
        }
      ],
      "mailing_address": {
        "city": "WOOD DALE",
        "state_or_country": "IL",
        "state_or_country_description": "IL",
        "street1": "1100 N WOOD DALE RD",
        "street2": null,
        "zip_code": "60191"
      },
      "name": "AAR CORP",
      "phone": "6302272000",
      "publication_id": "d32a0bdcf3627b78ad54445932ff5a2c8b680877a2414e3cf34dae57a2f357f1",
      "recent_filing_count": 1011,
      "retrieved_at": "2026-12-13T02:29:06Z",
      "sic": "3720",
      "sic_description": "Aircraft & Parts",
      "source_record_id": "0000001750",
      "source_url": "https://data.sec.gov/submissions/CIK0000001750.json",
      "state_of_incorporation": "DE",
      "submissions_url": "https://data.sec.gov/submissions/CIK0000001750.json",
      "tickers": [
        "AIR"
      ],
      "website": null
    }
  ],
  "source_url": "https://www.sec.gov/files/company_tickers_exchange.json",
  "total_records": 7953
}
```

### Response fields

| Field | Meaning |
|---|---|
| `publication_id` | The SHA-256 hash identifying the specific snapshot of the underlying ticker index file. |
| `total_records` | The total number of filer records available across the full index. |
| `records[].cik` | The ten-digit zero-padded Central Index Key assigned to the reporting entity by the SEC. |
| `records[].name` | The official registered corporate name of the filer. |
| `records[].tickers[]` | Stock ticker symbols associated with the company across reported trading venues. |
| `records[].sic` | The four-digit Standard Industrial Classification code categorizing the company's primary business activity. |
| `records[].fiscal_year_end` | The entity's fiscal year end represented as a four-character string in MMDD format. |
| `records[].filing_count` | The cumulative count of all regulatory submissions filed by the entity on EDGAR. |
| `records[].filing_files[].url` | Direct URL to a historical JSON overflow file containing older submission records for high-volume filers. |
| `records[].business_address.state_or_country` | Two-letter state postal abbreviation or country code for the filer's primary executive offices. |

### Notes

- To look up a single company profile without paginating the entire list, use [sec-edgar/companies-get](/apis/sec-edgar/companies-get).
- Pagination is controlled using `continuation`; passing a cursor after the underlying dataset updates returns an `invalid_input` error with issue code `publication_changed`.
- The `cik_from` parameter allows starting at or after a specific CIK value, but it is ignored when a `continuation` cursor is provided.
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/companies-list.json`](../../../catalog/models/sec-edgar/companies-list.json) · Store page: https://www.sandbase.ai/model/sec-edgar/companies-list
