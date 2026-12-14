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

Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code, publication date range and notice kind (contract notice / award / prior information), or a raw TED expert query. Each hit carries the publication number, title, buyer, dates, deadline, procedure, CPV codes, estimated value and TED links. Newest notices first (unless the raw query has its own SORT BY); page-number pagination. The default `scope: active` keeps only competition notices whose submission deadline has not passed (plus award and planning notices, which have none); `scope: all` includes expired notices.

### When to use

Search EU public procurement notices on TED (Tenders Electronic Daily) by full-text words, buyer country, CPV code, publication date range and notice kind (contract notice / award / prior information), or a raw TED expert query. Each hit carries the publication number, title, buyer, dates, deadline, procedure, CPV codes, estimated value and TED links. Newest notices first (unless the raw query has its own SORT BY); page-number pagination. The default `scope: active` keeps only competition notices whose submission deadline has not passed (plus award and planning notices, which have none); `scope: all` includes expired notices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/tenders-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "limit": 5,
  "next_page": 2,
  "observed_at_ms": 1789440452718,
  "page": 1,
  "query": "buyer-country=DEU",
  "records": [
    {
      "buyer": {
        "city": "Chemnitz",
        "country": "DEU",
        "name": "Justizvollzugsanstalt Chemnitz",
        "website": "https://www.justiz.sachsen.de/jvac"
      },
      "contract_conclusion_date": null,
      "contract_nature": "services",
      "cpv_codes": [
        "72500000"
      ],
      "cpv_main": "72500000",
      "deadline_receipt_requests": null,
      "deadline_receipt_tenders": "2026-10-22",
      "deadline_receipt_tenders_time": "12:00:00+02:00",
      "description": "Rahmenvertrag zur Erbringung von videogestützten Dolmetscherleistungen für die Justizvollzugseinrichtungen des Freistaates Sachsen",
      "dispatch_date": "2026-09-14",
      "document_urls": [
        "https://www.evergabe.sachsen.de/NetServer/TenderingProcedureDetails?function=_Details&TenderOID=54321-Tender-1a08f274348-502d9c4a293120e6"
      ],
      "estimated_value": null,
      "estimated_value_currency": null,
      "form_type": "competition",
      "legal_basis": "vgv",
      "links": {
        "html": "https://ted.europa.eu/en/notice/-/detail/635909-2026",
        "pdf": "https://ted.europa.eu/en/notice/635909-2026/pdf",
        "xml": "https://ted.europa.eu/en/notice/635909-2026/xml"
      },
      "lots": {
        "count": 1,
        "identifiers": [
          "LOT-0000"
        ],
        "titles": [
          "Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen"
        ]
      },
      "notice_id": "8a8f7230-eba1-4499-95f9-4ec91ab62f5f",
      "notice_kind": "contract_notice",
      "notice_subtype": "16",
      "notice_title_by_language": {
        "bul": "Гepмaния – Услуги, свързани с използване на компютри – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "ces": "Německo – Výpočetní služby – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "dan": "Tyskland – Servicevirksomhed i forbindelse med datamater – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "deu": "Deutschland – Datenverarbeitungsdienste – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "ell": "Γερμανία – Υπηρεσίες πληροφορικής – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "eng": "Germany – Computer-related services – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "est": "Saksamaa – Arvutiga seotud teenused – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "fin": "Saksa – Tietokonepalvelut – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "fra": "Allemagne – Services informatiques – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "gle": "An Ghearmáin – Computer-related services – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "hrv": "Njemačka – Usluge povezane s računalom – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "hun": "Németország – Számítógépekkel kapcsolatos szolgáltatások – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "ita": "Germania – Servizi informatici – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "lav": "Vācija – Datorsaistītie pakalpojumi – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "lit": "Vokietija – Su kompiuteriais susijusios paslaugos – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "mlt": "Il-Ġermanja – Servizzi relatati mal-kompjuter – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "nld": "Duitsland – Informaticadiensten – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "pol": "Niemcy – Komputerowe usługi pokrewne – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "por": "Alemanha – Serviços relacionados com a informática – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "ron": "Germania – Servicii informatice – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "slk": "Nemecko – Služby súvisiace s počítačmi – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "slv": "Nemčija – Z računalniki povezane storitve – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "spa": "Alemania – Servicios informáticos – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
        "swe": "Tyskland – Datortjänster – Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen"
      },
      "notice_type": "cn-standard",
      "official_languages": [
        "DEU"
      ],
      "ojs_sequence": 635909,
      "ojs_year": 2026,
      "place_of_performance_cities": [
        "Chemnitz"
      ],
      "place_of_performance_countries": [
        "DEU"
      ],
      "procedure_type": "open",
      "publication_date": "2026-09-15",
      "publication_number": "635909-2026",
      "source_url": "https://ted.europa.eu/en/notice/-/detail/635909-2026",
      "submission_urls": [
        "https://evergabe.sachsen.de"
      ],
      "title": "Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen",
      "title_by_language": {
        "deu": "Rahmenvertrag zur Erbringung videogestützer Dolmetscherleistungen"
      },
      "total_value": null,
      "total_value_currency": null,
      "winners": []
    }
  ],
  "scope": "all",
  "source_url": "https://ted.europa.eu/en/search/result?q=buyer-country%3DDEU",
  "timed_out": false,
  "total": 1250251
}
```

### Notes

- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/tenders-tenders.json`](../../../catalog/models/eur-lex/tenders-tenders.json) · Store page: https://www.sandbase.ai/model/eur-lex/tenders-tenders
