# SEC EDGAR Form D API: pricing, parameters and code examples

`sec-edgar/form-d` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After form_d_search, or with an accession number from a Form D link: how much a startup or fund raised or is raising, who runs it, which exemption it relies on and who sold the offering.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/form-d", "accession_number": "0002080612-26-000070"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/form-d', {'accession_number': '0002080612-26-000070'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/form-d", {
  "accession_number": "0002080612-26-000070"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/form-d", sandbase.Params{
	"accession_number": "0002080612-26-000070",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/form-d` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | Issuer CIK, with or without leading zeros. Optional: the accession's first ten digits are tried first (the issuer when it filed itself) and a notice filed by an agent is located through EDGAR full-text search.  |
| `accession_number` | string | yes | EDGAR accession number of the Form D or D/A with dashes (0002076887-26-000001), as form_d_search returns it. Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This API retrieves parsed details from an SEC Form D or D/A exempt offering filing directly from its primary XML document. It requires an EDGAR accession number and accepts an optional issuer Central Index Key (CIK). The returned data includes capital raised, target offering sizes, claiming exemptions, issuer profile, and listed related persons.

### Use cases

- Track capital raised and target amounts for venture funds or private startups.
- Verify claimed federal securities exemptions like Rule 506(b) or 506(c) on private placements.
- Map corporate leadership and related individuals associated with an exempt offering.
- Check broker-dealer sales commissions, finders' fees, and non-accredited investor participation counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/form-d" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession_number": "0002080612-26-000070", "cik": "2076887"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession_number` | string | Yes | EDGAR accession number of the Form D or D/A with dashes (0002076887-26-000001), as form_d_search returns it. Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | Issuer CIK, with or without leading zeros. Optional: the accession's first ten digits are tried first (the issuer when it filed itself) and a notice filed by an agent is located through EDGAR full-text search. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accession_number": "0002080612-26-000070",
  "additional_issuers": [],
  "aggregate_net_asset_value_range": null,
  "amounts_clarification": null,
  "business_combination_clarification": null,
  "date_of_first_sale": "2025-06-30",
  "federal_exemptions": [
    {
      "code": "06b",
      "label": "Rule 506(b)"
    }
  ],
  "filing_index_url": "https://www.sec.gov/Archives/edgar/data/2076887/000208061226000070/0002080612-26-000070-index.htm",
  "finders_fees": {
    "amount": 0,
    "is_estimate": false
  },
  "first_sale_yet_to_occur": false,
  "form": "D/A",
  "gross_proceeds_to_related_persons": {
    "amount": 0,
    "is_estimate": false
  },
  "has_non_accredited_investors": false,
  "industry_group": "Pooled Investment Fund",
  "investment_fund_type": "Venture Capital Fund",
  "is_40_act_fund": false,
  "is_amendment": true,
  "is_business_combination": false,
  "issuer": {
    "address": {
      "city": "AUSTIN",
      "state_or_country": "TX",
      "state_or_country_description": "TEXAS",
      "street1": "117 SEBASTIANS RUN",
      "street2": null,
      "zip_code": "78738"
    },
    "cik": "0002076887",
    "entity_type": "Limited Liability Company",
    "entity_type_other": null,
    "incorporation_age": "within_five_years",
    "jurisdiction_of_incorporation": "DELAWARE",
    "name": "JSTAR HORiZON FUND II LP",
    "phone": "512-589-1061",
    "previous_names": [],
    "year_of_incorporation": "2025"
  },
  "minimum_investment_accepted": 0,
  "number_non_accredited_investors": null,
  "observed_at_ms": 1797128954129,
  "offering_more_than_one_year": true,
  "other_security_description": null,
  "previous_accession_number": "0002076887-25-000001",
  "primary_doc_url": "https://www.sec.gov/Archives/edgar/data/2076887/000208061226000070/primary_doc.xml",
  "related_persons": [
    {
      "address": {
        "city": "Austin",
        "state_or_country": "TX",
        "state_or_country_description": "TEXAS",
        "street1": "117 Sebastians Run",
        "street2": null,
        "zip_code": "78738"
      },
      "first_name": "Jared",
      "last_name": "Leger",
      "middle_name": null,
      "name": "Jared Leger",
      "relationship_clarification": null,
      "relationships": [
        "Executive Officer"
      ]
    }
  ],
  "revenue_range": "Decline to Disclose",
  "sales_commissions": {
    "amount": 0,
    "is_estimate": false
  },
  "sales_commissions_clarification": null,
  "sales_compensation": [],
  "schema_version": "X0708",
  "security_types": [
    "equity"
  ],
  "signatures": [
    {
      "date": "2026-12-04",
      "issuer_name": "JSTAR HORiZON FUND II LP",
      "name": "Jared Leger",
      "signature": "/s/ Jared Leger",
      "title": "Principal"
    }
  ],
  "source_url": "https://www.sec.gov/Archives/edgar/data/2076887/000208061226000070/primary_doc.xml",
  "total_amount_sold": 61555320,
  "total_number_already_invested": 92,
  "total_offering_amount": 100000000,
  "total_offering_amount_indefinite": false,
  "total_remaining": 38444680,
  "total_remaining_indefinite": false,
  "use_of_proceeds_clarification": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `accession_number` | The unique 20-character EDGAR accession number formatted as ten digits, hyphen, two-digit year, hyphen, and six sequence digits. |
| `issuer.name` | The registered legal name of the entity issuing the securities. |
| `federal_exemptions[].code` | The regulatory code corresponding to the federal securities exemption claimed for the offering, such as '06b' or '3C.1'. |
| `total_offering_amount` | The total proposed size of the offering in US dollars, as reported on the form. |
| `total_amount_sold` | The total amount of securities sold to date under this offering in US dollars. |
| `total_remaining` | The remaining dollar amount available to be sold in the offering. |
| `total_number_already_invested` | The count of investors who have already purchased securities in the offering. |
| `related_persons[].name` | Full name of an executive officer, director, or promoter connected to the issuer. |
| `date_of_first_sale` | The date of the first sale in ISO 8601 YYYY-MM-DD format, or null if the sale has not yet occurred. |

### Notes

- The accession_number parameter must match the hyphenated pattern ^[0-9]{10}-[0-9]{2}-[0-9]{6}$; accession numbers can be located using [sec-edgar/form-d-search](/apis/sec-edgar/form-d-search).
- Providing the issuer CIK is optional, but it helps locate filings submitted through third-party filing agents when the accession prefix does not match the issuer CIK.
- Boolean flags such as total_offering_amount_indefinite and total_remaining_indefinite indicate when offering amounts are uncapped rather than fixed numerical figures.
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/form-d.json`](../../../catalog/models/sec-edgar/form-d.json) · Store page: https://www.sandbase.ai/model/sec-edgar/form-d
