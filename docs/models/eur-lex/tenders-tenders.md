# EUR-Lex Tenders API: pricing, parameters and code examples

`eur-lex/tenders-tenders` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code, publication date range and notice kind (contract notice / award / prior information), or a raw TED…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/tenders-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/tenders-tenders', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/tenders-tenders", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/tenders-tenders", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/tenders-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cpv` | string |  | CPV code, e.g. 72000000 (IT services). Pattern: ^[0-9]{8}$.  |
| `page` | number |  | Page.  |
| `text` | string |  | Words searched in the notice full text (all must match, stemmed by TED). Wrap a span in double quotes for an exact phrase, e.g. "Immersive Labs"; bare words and quoted phrases can be mixed.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Raw TED expert query, e.g. `buyer-name~("Deutsche Bahn")`; combined with the other filters using AND.  |
| `scope` | string |  | `active` (default): TED's non-archived notices, further restricted to competition notices whose deadline for receipt of tenders or requests is today (UTC) or later; notices without a submission deadline (awards,…  |
| `country` | string |  | Buyer country, ISO 3166-1 alpha-2 or alpha-3.  |
| `notice_type` | string |  | Notice type.  |
| `published_after` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `published_before` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API searches European public procurement notices published on Tenders Electronic Daily (TED). It accepts search parameters such as buyer country, CPV classification code, free-text keywords, publication date ranges, notice types, or raw TED expert queries. Responses return structured tender notices containing buyer information, submission deadlines, procedure types, CPV codes, and links to source documents.

### Use cases

- Track new public contract opportunities in specific sectors using 8-digit CPV codes.
- Monitor active tenders and submission deadlines published by contracting authorities in a target EU country.
- Search procurement notice text for specific technical keywords, vendor names, or project terms.
- Retrieve historical contract award notices and prior information notices for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/tenders-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country": "DEU"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Buyer country, ISO 3166-1 alpha-2 or alpha-3. |
| `cpv` | string | No | CPV code, e.g. 72000000 (IT services). Pattern: ^[0-9]{8}$. |
| `limit` | number | No | Limit. |
| `notice_type` | string | No | Notice type. |
| `page` | number | No | Page. |
| `published_after` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `published_before` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `query` | string | No | Raw TED expert query, e.g. `buyer-name~("Deutsche Bahn")`; combined with the other filters using AND. |
| `scope` | string | No | `active` (default): TED's non-archived notices, further restricted to competition notices whose deadline for receipt of tenders or requests is today (UTC) or later; notices without a submission deadline (awards, planning) are kept. `all`: every notice, including expired ones. |
| `text` | string | No | Words searched in the notice full text (all must match, stemmed by TED). Wrap a span in double quotes for an exact phrase, e.g. "Immersive Labs"; bare words and quoted phrases can be mixed. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "limit": 20,
  "next_page": 2,
  "observed_at_ms": 1797262401088,
  "page": 1,
  "query": "buyer-country=DEU AND (deadline-receipt-tender-date-lot>=20261214 OR deadline-receipt-request-date-lot>=20261214 OR NOT form-type=competition)",
  "records": [
    {
      "buyer": {
        "city": "Aschheim",
        "country": "DEU",
        "name": "Gemeinde Aschheim",
        "website": "https://www.aschheim.de"
      },
      "contract_conclusion_date": null,
      "contract_nature": "works",
      "cpv_codes": [
        "45000000"
      ],
      "cpv_main": "45000000",
      "deadline_receipt_requests": null,
      "deadline_receipt_tenders": "2027-01-19",
      "deadline_receipt_tenders_time": "10:55:00+01:00",
      "description": "Art und Umfang der wesentlichen Leistung: Im Zuge des Ersatzneubaus der Aula mit Teilunterkellerung sowie der Erweiterung der Kelten-Grundschule in Aschheim ...",
      "dispatch_date": "2026-12-11",
      "document_urls": [
        "https://www.staatsanzeiger-eservices.de/aJs/EFormsBekVuUrl?z_param=332788"
      ],
      "estimated_value": null,
      "estimated_value_currency": null,
      "form_type": "competition",
      "legal_basis": "vob-a-eu",
      "links": {
        "html": "https://ted.europa.eu/en/notice/-/detail/868278-2026",
        "pdf": "https://ted.europa.eu/en/notice/868278-2026/pdf",
        "xml": "https://ted.europa.eu/en/notice/868278-2026/xml"
      },
      "lots": {
        "count": 1,
        "identifiers": [
          "LOT-0001"
        ],
        "titles": [
          "Gebäudeautomation"
        ]
      },
      "notice_id": "e3c7d895-7ccc-4181-8085-0cd27c42d97c",
      "notice_kind": "contract_notice",
      "notice_subtype": "16",
      "notice_title_by_language": {
        "bul": "Гepмaния – Строителни и монтажни работи – Gebäudeautomation",
        "ces": "Německo – Stavební práce – Gebäudeautomation",
        "dan": "Tyskland – Bygge- og anlægsarbejder – Gebäudeautomation",
        "deu": "Deutschland – Bauarbeiten – Gebäudeautomation",
        "ell": "Γερμανία – Κατασκευαστικές εργασίες – Gebäudeautomation",
        "eng": "Germany – Construction work – Gebäudeautomation",
        "est": "Saksamaa – Ehitustööd – Gebäudeautomation",
        "fin": "Saksa – Rakennustyöt – Gebäudeautomation",
        "fra": "Allemagne – Travaux de construction – Gebäudeautomation",
        "gle": "An Ghearmáin – Construction work – Gebäudeautomation",
        "hrv": "Njemačka – Građevinski radovi – Gebäudeautomation",
        "hun": "Németország – Építési munkák – Gebäudeautomation",
        "ita": "Germania – Lavori di costruzione – Gebäudeautomation",
        "lav": "Vācija – Celtniecības darbi – Gebäudeautomation",
        "lit": "Vokietija – Statybos darbai – Gebäudeautomation",
        "mlt": "Il-Ġermanja – Xogħol tal-kostruzzjoni – Gebäudeautomation",
        "nld": "Duitsland – Bouwwerkzaamheden – Gebäudeautomation",
        "pol": "Niemcy – Roboty budowlane – Gebäudeautomation",
        "por": "Alemanha – Construção – Gebäudeautomation",
        "ron": "Germania – Lucrări de construcţii – Gebäudeautomation",
        "slk": "Nemecko – Stavebné práce – Gebäudeautomation",
        "slv": "Nemčija – Gradbena dela – Gebäudeautomation",
        "spa": "Alemania – Trabajos de construcción – Gebäudeautomation",
        "swe": "Tyskland – Anläggningsarbete – Gebäudeautomation"
      },
      "notice_type": "cn-standard",
      "official_languages": [
        "DEU"
      ],
      "ojs_sequence": 868278,
      "ojs_year": 2026,
      "place_of_performance_cities": [],
      "place_of_performance_countries": [
        "DEU"
      ],
      "procedure_type": "open",
      "publication_date": "2026-12-14",
      "publication_number": "868278-2026",
      "source_url": "https://ted.europa.eu/en/notice/-/detail/868278-2026",
      "submission_urls": [
        "https://staatsanzeiger-eservices.de"
      ],
      "title": "Gebäudeautomation",
      "title_by_language": {
        "deu": "Gebäudeautomation"
      },
      "total_value": null,
      "total_value_currency": null,
      "winners": []
    }
  ],
  "scope": "active",
  "source_url": "https://ted.europa.eu/en/search/result?q=buyer-country%3DDEU+AND+%28deadline-receipt-tender-date-lot%3E%3D20261214+OR+deadline-receipt-request-date-lot%3E%3D...",
  "timed_out": false,
  "total": 31331
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page` | The page number for the subsequent batch of results, or null if there are no more pages. |
| `records[].notice_id` | Unique UUID assigned to the procurement notice. |
| `records[].publication_number` | Official TED publication number formatted as sequence-year (for example, 868278-2026). |
| `records[].notice_kind` | Classification of the notice, such as contract_notice. |
| `records[].buyer.name` | Legal name of the contracting authority or entity purchasing the works, supplies, or services. |
| `records[].cpv_main` | Primary eight-digit Common Procurement Vocabulary (CPV) classification code. |
| `records[].deadline_receipt_tenders` | Deadline date for submitting tenders, formatted as YYYY-MM-DD. |
| `records[].procedure_type` | Procurement procedure applied to the tender, such as open. |
| `records[].links.html` | Direct URL to view the notice on the official TED portal. |

### Notes

- Pagination is controlled using the `page` and `limit` query parameters, with the next available page reflected in `next_page`.
- Date filter parameters (`published_after` and `published_before`) require the `YYYY-MM-DD` format, and `cpv` requires an exact 8-digit numeric string.
- The `scope` parameter defaults to `active`, which omits expired competition notices; set `scope` to `all` to include past deadlines and archived notices.
- To retrieve comprehensive details for a single notice, query [eur-lex/tenders-tender](/apis/eur-lex/tenders-tender) using the notice identifier.
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/tenders-tenders.json`](../../../catalog/models/eur-lex/tenders-tenders.json) · Store page: https://www.sandbase.ai/model/eur-lex/tenders-tenders
