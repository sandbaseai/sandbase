# UN Comtrade Dataset Metadata API: pricing, parameters and code examples

`un-comtrade/dataset-metadata` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

How a reporter's figures for a year were compiled (CIF vs FOB, general vs special trade system, source agency note, revision date) before comparing them with another reporter's.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/dataset-metadata", "period": "2012", "reporter_code": "156"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/dataset-metadata', {'period': '2012', 'reporter_code': '156'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/dataset-metadata", {
  "period": "2012",
  "reporter_code": "156"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/dataset-metadata", sandbase.Params{
	"period": "2012",
	"reporter_code": "156",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/dataset-metadata` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string | yes | Period(s) YYYY or YYYYMM, comma-separated. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$.  |
| `freq_code` | string |  | Frequency: A annual (period YYYY), M monthly (period YYYYMM).  |
| `type_code` | string |  | Type of trade: C commodities (goods), S services.  |
| `reporter_code` | string | yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `classification` | string |  | Product classification in the URL path: HS (as reported, any HS edition), H0-H6 (a specific HS edition), S1-S4 (SITC), BE/BE5 (BEC), EB/EB10/EB02/EBS (EBOPS, services).  |

## Details

This API retrieves methodology and valuation metadata for UN Comtrade datasets for specified reporting countries and time periods. It returns compiler details such as trade systems, valuation methods (CIF vs. FOB), partner attribution rules, currency conversion factors, and official publication notes. Requests require a reporter code and period, with optional parameters to specify trade type, frequency, and product classification.

### Use cases

- Verify whether a country's import and export figures use CIF or FOB valuation before running cross-country comparisons.
- Check whether a dataset follows the General or Special trade system to properly interpret re-export statistics.
- Retrieve the original currency conversion factor applied to trade flows for a specific reporting year.
- Review the source agency's release notes and publication timestamps to confirm if a dataset has been revised.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/dataset-metadata" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"period": "2012", "reporter_code": "156"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `classification` | string | No | Product classification in the URL path: HS (as reported, any HS edition), H0-H6 (a specific HS edition), S1-S4 (SITC), BE/BE5 (BEC), EB/EB10/EB02/EBS (EBOPS, services). |
| `freq_code` | string | No | Frequency: A annual (period YYYY), M monthly (period YYYYMM). |
| `period` | string | Yes | Period(s) YYYY or YYYYMM, comma-separated. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$. |
| `reporter_code` | string | Yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `type_code` | string | No | Type of trade: C commodities (goods), S services. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "datasets": [
    {
      "dataset_code": "20156201201092100",
      "freq_code": "A",
      "notes": [
        {
          "classification_code": "H4",
          "currency": "USD",
          "export_conv_factor": "1",
          "export_partner2_country": "N/A",
          "export_partner_country": "Last Known Destination",
          "export_valuation": "FOB",
          "import_conv_factor": "1",
          "import_partner2_country": "N/A",
          "import_partner_country": "Origin",
          "import_valuation": "CIF",
          "publication_date": "2013-05-23T00:02:51.357",
          "publication_note": "New data: Data for this year is published for the first time; the data was received from/through the General Administration of Customs of China on 20 May 2013.",
          "reporter_description": "China",
          "trade_system": "General"
        }
      ],
      "period": "2012",
      "reporter_code": 156,
      "type_code": "C"
    }
  ],
  "observed_at_ms": 1797167776857,
  "request": {
    "classification": "HS",
    "freq_code": "A",
    "period": "2012",
    "reporter_code": "156",
    "type_code": "C"
  },
  "source_url": "https://comtradeapi.un.org/public/v1/getMetadata/C/A/HS?reporterCode=156&period=2012"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of dataset metadata records returned for the query. |
| `datasets[].dataset_code` | The unique internal identifier for the specific UN Comtrade dataset release. |
| `datasets[].reporter_code` | The UN M49 numeric country code of the reporting entity (for example, 156 for China). |
| `datasets[].notes[].trade_system` | The trade system methodology used by the reporter, such as 'General' or 'Special'. |
| `datasets[].notes[].import_valuation` | The valuation standard applied to import records, typically 'CIF' (Cost, Insurance, and Freight). |
| `datasets[].notes[].export_conv_factor` | The exchange rate conversion factor applied to transform export values into US dollars. |
| `datasets[].notes[].publication_note` | Official release notes from the reporting agency describing data revisions, coverage notes, or source details. |
| `datasets[].notes[].publication_date` | The ISO 8601 timestamp indicating when the dataset was published. |

### Notes

- Reporter codes must be numeric UN M49 identifiers, which can be retrieved using [un-comtrade/reference-codes](/apis/un-comtrade/reference-codes).
- The period parameter accepts four-digit years (YYYY) for annual data or six-digit values (YYYYMM) for monthly data, and supports comma-separated lists.
- If no published dataset matches the requested reporter, period, and classification parameters, the endpoint returns a not_found status.
- Data comes from UN Comtrade and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/dataset-metadata.json`](../../../catalog/models/un-comtrade/dataset-metadata.json) · Store page: https://www.sandbase.ai/model/un-comtrade/dataset-metadata
