# EUR-Lex Tenders Tender API: pricing, parameters and code examples

`eur-lex/tenders-tender` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One TED procurement notice by publication number (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/tenders-tender", "publication_number": "533475-2026"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/tenders-tender', {'publication_number': '533475-2026'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/tenders-tender", {
  "publication_number": "533475-2026"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/tenders-tender", sandbase.Params{
	"publication_number": "533475-2026",
})
```

Same call via the path form: `POST /v1/api/eur-lex/tenders-tender` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `publication_number` | string | yes | TED publication number, number-year. Pattern: ^[0-9]{1,8}-[0-9]{4}$.  |

## Details

This API retrieves detailed metadata for a single Tenders Electronic Daily (TED) public procurement notice using its publication number. It returns the contract description, buyer organization details, submission deadlines, procedure types, CPV codes, lot breakdowns, financial values, and direct links to official documents. To search across multiple notices before fetching single records, use [eur-lex/tenders-tenders](/apis/eur-lex/tenders-tenders).

### Use cases

- Retrieve contract requirements and tender submission deadlines for a specific European procurement notice.
- Extract buyer profile and contact information to map public sector purchasing entities.
- Monitor estimated procurement contract values, lot structures, and associated CPV classification codes.
- Access direct URLs for procurement documents, official TED portal pages, and raw XML or PDF sources.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/tenders-tender" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publication_number": "533475-2026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publication_number` | string | Yes | TED publication number, number-year. Pattern: ^[0-9]{1,8}-[0-9]{4}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "notice": {
    "buyer": {
      "city": "Ostrava",
      "country": "CZE",
      "name": "Fakultní nemocnice Ostrava",
      "website": "http://www.fno.cz"
    },
    "contract_conclusion_date": null,
    "contract_nature": "supplies",
    "cpv_codes": [
      "48180000"
    ],
    "cpv_main": "48180000",
    "deadline_receipt_requests": null,
    "deadline_receipt_tenders": "2026-08-13",
    "deadline_receipt_tenders_time": "09:00:00+02:00",
    "description": "Předmětem plnění veřejné zakázky je dodávka, instalace a implementace integrační sběrnice (dále jen ESB) v rozsahu: • dodávka ESB, • dodávka nezbytného systé...",
    "dispatch_date": "2026-07-31",
    "document_urls": [
      "https://www.egordion.cz/nabidkaGORDION/profilFakultninemocniceOstrava"
    ],
    "estimated_value": 23786048,
    "estimated_value_currency": "CZK",
    "form_type": "competition",
    "legal_basis": null,
    "links": {
      "html": "https://ted.europa.eu/en/notice/-/detail/533475-2026",
      "pdf": "https://ted.europa.eu/en/notice/533475-2026/pdf",
      "xml": "https://ted.europa.eu/en/notice/533475-2026/xml"
    },
    "lots": {
      "count": 1,
      "identifiers": [
        "LOT-0001"
      ],
      "titles": [
        "Implementace a provoz integrační sběrnice"
      ]
    },
    "notice_id": "8ad6d2a8-2fc6-494a-a2b3-7ce43aa3dc67",
    "notice_kind": "contract_notice",
    "notice_subtype": "16",
    "notice_title_by_language": {
      "bul": "Чехия – Медицински софтуерни пакети – Implementace a provoz integrační sběrnice",
      "ces": "Česko – Balík programů pro zdravotnictví – Implementace a provoz integrační sběrnice",
      "dan": "Tjekkiet – Programpakke til medicinsk brug – Implementace a provoz integrační sběrnice",
      "deu": "Tschechien – Medizinsoftwarepaket – Implementace a provoz integrační sběrnice",
      "ell": "Τσεχία – Πακέτα ιατρικού λογισμικού – Implementace a provoz integrační sběrnice",
      "eng": "Czechia – Medical software package – Implementace a provoz integrační sběrnice",
      "est": "Tšehhi – Meditsiinitarkvara pakett – Implementace a provoz integrační sběrnice",
      "fin": "Tšekki – Lääketieteelliset ohjelmatuotteet – Implementace a provoz integrační sběrnice",
      "fra": "Tchéquie – Logiciels médicaux – Implementace a provoz integrační sběrnice",
      "gle": "An tSeicia – Medical software package – Implementace a provoz integrační sběrnice",
      "hrv": "Češka – Medicinski programski paket – Implementace a provoz integrační sběrnice",
      "hun": "Csehország – Orvosi szoftvercsomag – Implementace a provoz integrační sběrnice",
      "ita": "Cechia – Pacchetti software medici – Implementace a provoz integrační sběrnice",
      "lav": "Čehija – Medicīnas programmatūras pakotne – Implementace a provoz integrační sběrnice",
      "lit": "Čekija – Medicinos programinės įrangos paketai – Implementace a provoz integrační sběrnice",
      "mlt": "Iċ-Ċekja – Pakkett ta' softwer mediku – Implementace a provoz integrační sběrnice",
      "nld": "Tsjechië – Medische software – Implementace a provoz integrační sběrnice",
      "pol": "Czechy – Pakiety oprogramowania medycznego – Implementace a provoz integrační sběrnice",
      "por": "Chéquia – Pacote de software para medicina – Implementace a provoz integrační sběrnice",
      "ron": "Cehia – Pachete software pentru uz medical – Implementace a provoz integrační sběrnice",
      "slk": "Česko – Softvérový balík pre zdravotníctvo – Implementace a provoz integrační sběrnice",
      "slv": "Češka – Programski paket za medicino – Implementace a provoz integrační sběrnice",
      "spa": "Chequia – Paquetes de software médico – Implementace a provoz integrační sběrnice",
      "swe": "Tjeckien – Medicinsk programvara – Implementace a provoz integrační sběrnice"
    },
    "notice_type": "cn-standard",
    "official_languages": [
      "CES"
    ],
    "ojs_sequence": 533475,
    "ojs_year": 2026,
    "place_of_performance_cities": [],
    "place_of_performance_countries": [
      "CZE"
    ],
    "procedure_type": "open",
    "publication_date": "2026-08-03",
    "publication_number": "533475-2026",
    "source_url": "https://ted.europa.eu/en/notice/-/detail/533475-2026",
    "submission_urls": [
      "https://www.egordion.cz/nabidkaGORDION/profilFakultninemocniceOstrava"
    ],
    "title": "Implementace a provoz integrační sběrnice",
    "title_by_language": {
      "ces": "Implementace a provoz integrační sběrnice"
    },
    "total_value": 23786048,
    "total_value_currency": "CZK",
    "winners": []
  },
  "observed_at_ms": 1797262399846,
  "publication_number": "533475-2026",
  "source_url": "https://ted.europa.eu/en/notice/-/detail/533475-2026"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `publication_number` | The standard identifier for the tender notice formatted as number-year. |
| `notice.buyer` | Information about the contracting authority, including name, city, country code, and official website. |
| `notice.cpv_main` | Main Common Procurement Vocabulary (CPV) code categorizing the primary scope of the tender. |
| `notice.deadline_receipt_tenders` | The deadline date for tender submissions in YYYY-MM-DD format. |
| `notice.deadline_receipt_tenders_time` | The deadline time for tender submissions including UTC offset. |
| `notice.estimated_value` | The estimated total value of the contract expressed as a numeric amount. |
| `notice.estimated_value_currency` | The ISO currency code for the estimated contract value, such as CZK. |
| `notice.lots` | Details on the procurement subdivision, including lot count, identifiers, and lot titles. |
| `notice.links` | Direct URLs to view or download the tender notice in HTML, PDF, or XML formats on the TED portal. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the data was retrieved. |

### Notes

- The 'publication_number' parameter requires the format '^[0-9]{1,8}-[0-9]{4}$' (e.g., '533475-2026').
- Fields such as 'winners' and 'contract_conclusion_date' are null or empty arrays for active competition notices and populate only on contract award notices.
- To discover publication numbers or filter procurement notices by category and date, use [eur-lex/tenders-tenders](/apis/eur-lex/tenders-tenders).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/tenders-tender.json`](../../../catalog/models/eur-lex/tenders-tender.json) · Store page: https://www.sandbase.ai/model/eur-lex/tenders-tender
