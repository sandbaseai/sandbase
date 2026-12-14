# SEC EDGAR Companies Get API: pricing, parameters and code examples

`sec-edgar/companies-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

A single filer's profile or its complete filing history page by page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/companies-get", "cik": "320193"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/companies-get', {'cik': '320193'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/companies-get", {
  "cik": "320193"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/companies-get", sandbase.Params{
	"cik": "320193",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/companies-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string | yes | SEC Central Index Key, with or without leading zeros.  |
| `filings_page` | number |  | Which filings page to include: 0 = recent, n = filings.files[n-1]. Omit for the profile only.  |

## Details

This API returns company identity information, organizational attributes, addresses, and optional paginated filing records for an SEC filer. It requires an SEC Central Index Key (CIK) as input and accepts an optional page number to include filing submissions. Omitting the page number returns only the entity's profile record.

### Use cases

- Look up a company's current SIC code, fiscal year end, and registered business address by CIK.
- Audit historical name changes and their respective effective date ranges.
- Inspect the total filing count and locate overflow JSON partition files for historical submissions.
- Walk through historical filings page by page using sequential page index requests.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/companies-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | Yes | SEC Central Index Key, with or without leading zeros. |
| `filings_page` | number | No | Which filings page to include: 0 = recent, n = filings.files[n-1]. Omit for the profile only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filings": null,
  "filings_page": null,
  "filings_page_count": 2,
  "filings_page_url": null,
  "has_more_filings": false,
  "observed_at_ms": 1797128946665,
  "publication_id": "303b9b9a5b32474c109f1760e5035185f7aee83f526b597d6ef276b89eed535a",
  "record": {
    "business_address": {
      "city": "CUPERTINO",
      "state_or_country": "CA",
      "state_or_country_description": "CA",
      "street1": "ONE APPLE PARK WAY",
      "street2": null,
      "zip_code": "95014"
    },
    "category": "Large accelerated filer",
    "cik": "0000320193",
    "content_hash": "303b9b9a5b32474c109f1760e5035185f7aee83f526b597d6ef276b89eed535a",
    "ein": "942404110",
    "entity_type": "operating",
    "exchanges": [
      "Nasdaq"
    ],
    "filing_count": 2289,
    "filing_files": [
      {
        "filing_count": 1287,
        "filing_from": "1994-01-26",
        "filing_to": "2015-10-07",
        "name": "CIK0000320193-submissions-001.json",
        "url": "https://data.sec.gov/submissions/CIK0000320193-submissions-001.json"
      }
    ],
    "fiscal_year_end": "0925",
    "former_names": [
      {
        "from": "2007-01-10T05:00:00.000Z",
        "name": "APPLE INC",
        "to": "2019-08-05T04:00:00.000Z"
      }
    ],
    "investor_website": null,
    "latest_filing_date": "2026-12-10",
    "lei": null,
    "listings": [],
    "mailing_address": {
      "city": "CUPERTINO",
      "state_or_country": "CA",
      "state_or_country_description": "CA",
      "street1": "ONE APPLE PARK WAY",
      "street2": null,
      "zip_code": "95014"
    },
    "name": "Apple Inc.",
    "phone": "(408) 996-1010",
    "publication_id": "303b9b9a5b32474c109f1760e5035185f7aee83f526b597d6ef276b89eed535a",
    "recent_filing_count": 1002,
    "retrieved_at": "2026-12-13T02:29:06Z",
    "sic": "3571",
    "sic_description": "Electronic Computers",
    "source_record_id": "0000320193",
    "source_url": "https://data.sec.gov/submissions/CIK0000320193.json",
    "state_of_incorporation": "CA",
    "submissions_url": "https://data.sec.gov/submissions/CIK0000320193.json",
    "tickers": [
      "AAPL"
    ],
    "website": null
  },
  "source_url": "https://data.sec.gov/submissions/CIK0000320193.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `record.cik` | The 10-digit, zero-padded Central Index Key assigned to the entity by the SEC. |
| `record.sic` | The four-digit Standard Industrial Classification code representing the entity's industry. |
| `record.filing_count` | Total number of SEC filings submitted by this entity across all years. |
| `record.filing_files[].url` | HTTPS URL pointing to an individual historical filing archive partition file. |
| `record.former_names[].name` | Previous legal entity name used in earlier SEC filings. |
| `record.former_names[].from` | ISO 8601 UTC timestamp indicating when the entity began filing under the former name. |
| `record.business_address.street1` | First line of the company's physical business street address. |
| `filings_page_count` | Total count of available filings pages, including page 0 for recent filings and overflow archive files. |
| `publication_id` | SHA-256 hash identifying the exact version of the underlying submissions document. |

### Notes

- The `cik` parameter accepts numeric strings with or without leading zeros (for example, "320193" or "0000320193").
- Set `filings_page` to 0 to populate the `filings` object with up to 1,000 recent submissions, or supply an integer n ≥ 1 to retrieve the n-th older partition file.
- To look up CIK numbers across all tracked entities, use [sec-edgar/companies-list](/apis/sec-edgar/companies-list), or query specific document contents using [sec-edgar/filing](/apis/sec-edgar/filing).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/companies-get.json`](../../../catalog/models/sec-edgar/companies-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/companies-get
