# SEC EDGAR Concept API: pricing, parameters and code examples

`sec-edgar/concept` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Every reported value of one XBRL concept for a filer (Revenues, NetIncomeLoss, Assets, EarningsPerShareDiluted ...) straight from the SEC's companyconcept API (or the same concept in companyfacts when companyconcept…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/concept", "concept": "AccountsPayableCurrent"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/concept', {'concept': 'AccountsPayableCurrent'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/concept", {
  "concept": "AccountsPayableCurrent"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/concept", sandbase.Params{
	"concept": "AccountsPayableCurrent",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/concept` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `form` | string |  | Keep facts from one form, e.g. 10-K.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `unit` | string |  | Keep one unit, e.g. USD, shares, USD/shares.  |
| `limit` | number |  | Limit.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `concept` | string | yes | XBRL element name. Pattern: ^[A-Za-z0-9_]{1,200}$.  |
| `taxonomy` | string |  | Taxonomy.  |

## Details

This endpoint returns historical reported values for a single XBRL concept reported by an SEC filer, ordered with the newest period first. It requires an entity identifier—such as a CIK, ticker, or company name—along with an XBRL concept name. Optional filters allow scoping the results by form type, taxonomy, and measurement unit.

### Use cases

- Tracking a company's historical accounts payable or working capital over consecutive quarters and fiscal years.
- Extracting specific accounting line items like Revenues or NetIncomeLoss for valuation and financial modeling.
- Retrieving the exact SEC accession numbers and filing forms tied to specific reported financial metrics.
- Normalizing fundamental metrics across filings by filtering for a specific reporting unit such as USD or shares.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/concept" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193", "concept": "AccountsPayableCurrent"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `concept` | string | Yes | XBRL element name. Pattern: ^[A-Za-z0-9_]{1,200}$. |
| `form` | string | No | Keep facts from one form, e.g. 10-K. |
| `limit` | number | No | Limit. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `taxonomy` | string | No | Taxonomy. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |
| `unit` | string | No | Keep one unit, e.g. USD, shares, USD/shares. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cik": "0000320193",
  "concept": "AccountsPayableCurrent",
  "count": 144,
  "description": "Carrying value as of the balance sheet date of liabilities incurred (and for which invoices have typically been received) and payable to vendors for goods an...",
  "entity_name": "Apple Inc.",
  "facts": [
    {
      "accession_number": "0000320193-26-000026",
      "end": "2026-09-26",
      "filed": "2026-11-03",
      "fiscal_period": "FY",
      "fiscal_year": 2026,
      "form": "10-K",
      "frame": "CY2026Q3I",
      "start": null,
      "unit": "USD",
      "value": 82252000000
    }
  ],
  "label": "Accounts Payable, Current",
  "observed_at_ms": 1797128948000,
  "query": {
    "form": null,
    "limit": 200,
    "unit": null
  },
  "source_url": "https://data.sec.gov/api/xbrl/companyconcept/CIK0000320193/us-gaap/AccountsPayableCurrent.json",
  "taxonomy": "us-gaap",
  "total_facts": 144
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cik` | The 10-digit Central Index Key identifier of the filer, padded with leading zeros. |
| `concept` | The standard XBRL element name representing the reported financial metric. |
| `entity_name` | The legal name of the reporting entity as registered with the SEC. |
| `facts[].accession_number` | The unique SEC filing accession number where this fact was reported. |
| `facts[].end` | The end date of the reporting period in YYYY-MM-DD format. |
| `facts[].fiscal_period` | The fiscal period for the reported value, such as FY for full year or Q1-Q4 for quarters. |
| `facts[].fiscal_year` | The 4-digit fiscal year corresponding to the reported fact. |
| `facts[].form` | The SEC filing form type where the value was disclosed, such as 10-K or 10-Q. |
| `facts[].unit` | The measurement unit of the reported value, such as USD or shares. |
| `facts[].value` | The numeric value reported for the concept during the specified period. |

### Notes

- Companies can be identified using `cik` (with or without leading zeros), `ticker`, or company `name`.
- The `taxonomy` parameter defaults to standard taxonomies like `us-gaap` if not specified.
- Use the `limit`, `form`, and `unit` parameters to restrict the volume and scope of returned facts.
- To access full company fact sets or broader filings, use [sec-edgar/facts-list](/apis/sec-edgar/facts-list) or [sec-edgar/filings](/apis/sec-edgar/filings).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/concept.json`](../../../catalog/models/sec-edgar/concept.json) · Store page: https://www.sandbase.ai/model/sec-edgar/concept
