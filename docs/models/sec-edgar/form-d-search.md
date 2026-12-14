# SEC EDGAR Form D Search API: pricing, parameters and code examples

`sec-edgar/form-d-search` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Private fundraising disclosed to the SEC: which startups or funds filed a Form D this week, a company's Form D history (pass cik), recent Biotechnology raises in California, or new pooled investment funds.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/form-d-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/form-d-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/form-d-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/form-d-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/sec-edgar/form-d-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Latest filing date. Alone, the range starts on 2001-01-01. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `cik` | string |  | Issuer CIK, with or without leading zeros, to list one issuer's notices.  |
| `from` | string |  | Earliest filing date. Alone, the range runs to today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `page` | number |  | 1-based page of 100 notices; EDGAR serves at most 100 pages.  |
| `query` | string |  | Issuer name or free text matched against the notice; wrap phrases in double quotes.  |
| `state` | string |  | EDGAR state or country code of the principal place of business, such as CA, NY or 2M (Germany). Pattern: ^[A-Za-z0-9]{2}$.  |
| `industry_group` | string |  | Form D industry group as printed on the notice, matched as a phrase: Biotechnology, Pharmaceuticals, Other Health Care, Computers, Telecommunications, Other Technology, Pooled Investment Fund, Investing, Commercial…  |
| `include_amendments` | boolean |  | Also return D/A amendments. Off: amendments are dropped from each page of 100, so a page can hold fewer results.  |

## Details

This API searches SEC EDGAR Form D notices of exempt securities offerings for private placements, venture rounds, and private funds. It accepts search filters such as issuer CIK, free text or company name, standard industry group, principal place of business state, and filing date ranges. Results return notice metadata including accession numbers, filing dates, claimed federal exemptions, and direct links to filing documents.

### Use cases

- Track newly filed Form D capital raises submitted by startups or private investment funds during a specific date window.
- Monitor private placement activity within a specific industry group and geographic state, such as biotechnology firms in California.
- Retrieve the historical exempt offering filings for a specific entity using its SEC CIK number.
- Screen for offerings claiming specific regulatory safe harbors like Rule 506(b) or Rule 506(c).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/form-d-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from": "2026-12-01", "industry_group": "Biotechnology", "state": "CA", "to": "2026-12-05"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | Issuer CIK, with or without leading zeros, to list one issuer's notices. |
| `from` | string | No | Earliest filing date. Alone, the range runs to today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `include_amendments` | boolean | No | Also return D/A amendments. Off: amendments are dropped from each page of 100, so a page can hold fewer results. |
| `industry_group` | string | No | Form D industry group as printed on the notice, matched as a phrase: Biotechnology, Pharmaceuticals, Other Health Care, Computers, Telecommunications, Other Technology, Pooled Investment Fund, Investing, Commercial Banking, Insurance, Residential, Commercial, REITS and Finance, Other Real Estate, Oil and Gas, Business Services, Manufacturing, Retailing, Restaurants, Agriculture, Other. |
| `page` | number | No | 1-based page of 100 notices; EDGAR serves at most 100 pages. |
| `query` | string | No | Issuer name or free text matched against the notice; wrap phrases in double quotes. |
| `state` | string | No | EDGAR state or country code of the principal place of business, such as CA, NY or 2M (Germany). Pattern: ^[A-Za-z0-9]{2}$. |
| `to` | string | No | Latest filing date. Alone, the range starts on 2001-01-01. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "has_more": false,
  "next_page": null,
  "observed_at_ms": 1797128954364,
  "page": 1,
  "page_size": 100,
  "query": {
    "cik": null,
    "from": "2026-12-01",
    "include_amendments": false,
    "industry_group": "Biotechnology",
    "page": 1,
    "query": null,
    "state": "CA",
    "to": "2026-12-05"
  },
  "results": [
    {
      "accession_number": "0001231919-26-001667",
      "business_location": "San Carlos, CA",
      "business_state": "CA",
      "cik": "0002109704",
      "federal_exemptions": [
        "06b"
      ],
      "file_number": "021-606775",
      "filing_date": "2026-12-03",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/2109704/000123191926001667/0001231919-26-001667-index.htm",
      "form": "D",
      "incorporation_state": "DE",
      "is_amendment": false,
      "issuer_name": "Ventaris Surgical, Inc.",
      "issuers": [
        {
          "cik": "0002109704",
          "name": "Ventaris Surgical, Inc."
        }
      ],
      "primary_doc_url": "https://www.sec.gov/Archives/edgar/data/2109704/000123191926001667/primary_doc.xml"
    }
  ],
  "scanned": 4,
  "source_url": "https://efts.sec.gov/LATEST/search-index?forms=D&sort=desc&from=0&q=%22Biotechnology%22&dateRange=custom&startdt=2026-12-01&enddt=2026-12-05&locationCodes=CA",
  "total": 4,
  "total_relation": "eq"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of matching Form D notices returned in the current page. |
| `has_more` | A boolean indicating whether additional result pages are available beyond the current page. |
| `results[].accession_number` | The unique SEC EDGAR accession number assigned to the filing, formatted as a 20-character string with hyphens. |
| `results[].cik` | The 10-digit Central Index Key identifier of the primary filing issuer. |
| `results[].filing_date` | The date the Form D was submitted to the SEC, formatted as YYYY-MM-DD. |
| `results[].federal_exemptions[]` | The federal exemption codes claimed for the offering, such as '06b' for Rule 506(b). |
| `results[].business_location` | The city and state of the issuer's principal place of business. |
| `results[].incorporation_state` | The two-character jurisdiction or state code where the issuer is legally organized. |
| `results[].primary_doc_url` | The direct URL to the primary XML document of the Form D filing on SEC EDGAR. |
| `scanned` | The total number of raw EDGAR search records inspected before filtering out excluded amendment filings. |

### Notes

- Dates passed to 'from' and 'to' must use the YYYY-MM-DD format, and 'state' expects a two-character EDGAR jurisdiction code.
- By default, 'include_amendments' is false and excludes Form D/A filings; because excluded amendments are discarded from the 100-item batch, 'count' can be smaller than 'page_size'.
- Pagination is 1-based and restricted by the underlying SEC EDGAR search index to a maximum of 100 pages.
- To retrieve granular offering figures, investors, and executive details for a specific notice, pass its accession number to [sec-edgar/form-d](/apis/sec-edgar/form-d).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/form-d-search.json`](../../../catalog/models/sec-edgar/form-d-search.json) · Store page: https://www.sandbase.ai/model/sec-edgar/form-d-search
