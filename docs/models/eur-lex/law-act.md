# EUR-Lex Law Act API: pricing, parameters and code examples

`eur-lex/law-act` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Metadata record for one EU legal act identified by CELEX number or by type/year/number (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-act"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-act', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-act", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-act", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-act` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted EUR-Lex act URL instead of `celex` or `type`/`year`/`number`: legal-content/<LANG>/TXT\|ALL/?uri=CELEX:<celex>, LexUriServ.do?uri=CELEX:<celex>, or /eli/<reg\|dir\|dec>/<year>/<number>/oj[/<lang>]. Its language is…  |
| `type` | string |  | Use with `year` and `number` instead of `celex`.  |
| `year` | number |  | Year.  |
| `celex` | string |  | CELEX number, e.g. 32016R0679 (GDPR) or 32019L1937.  |
| `number` | number |  | Number.  |
| `language` | string |  | ISO 639-1 code of an official EU language for the title (en, de, fr, ...).  |

## Details

This API retrieves metadata for an individual European Union legal act, including its European Legislation Identifier (ELI), validity status, relevant dates, classifications, and relationship to other acts. Acts can be targeted by CELEX identifier, by combining type, year, and number, or by passing a direct EUR-Lex URL. It also supports selecting the language used for the returned title.

### Use cases

- Verify whether a specific EU directive or regulation is currently in force.
- Retrieve key legislative dates, such as entry into force and transposition deadlines.
- Trace legislative history through cross-references to amending, amended, or repealed acts.
- Obtain links to official publications and consolidated versions for a known CELEX document.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-act" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"celex": "32016R0679"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `celex` | string | No | CELEX number, e.g. 32016R0679 (GDPR) or 32019L1937. |
| `language` | string | No | ISO 639-1 code of an official EU language for the title (en, de, fr, ...). |
| `number` | number | No | Number. |
| `type` | string | No | Use with `year` and `number` instead of `celex`. |
| `url` | string | No | Pasted EUR-Lex act URL instead of `celex` or `type`/`year`/`number`: legal-content/<LANG>/TXT/ALL/?uri=CELEX:<celex>, LexUriServ.do?uri=CELEX:<celex>, or /eli/<reg/dir/dec>/<year>/<number>/oj[/<lang>]. Its language is used unless `language` is given. |
| `year` | number | No | Year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "act": {
    "amended_by": [],
    "amends": [],
    "authors": [
      "CONSIL"
    ],
    "celex": "32016R0679",
    "cellar_uri": "http://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1",
    "consolidated_versions": [
      {
        "as_of_date": "2018-05-25",
        "celex": "01995L0046-20180525",
        "eur_lex_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:01995L0046-20180525"
      }
    ],
    "date_document": "2016-04-27",
    "date_end_of_validity": null,
    "date_signature": "2016-04-27",
    "dates_entry_into_force": [
      "2016-05-24"
    ],
    "directory_codes": [
      "152020"
    ],
    "eli": "http://data.europa.eu/eli/reg/2016/679/oj",
    "eurovoc": [
      {
        "code": "2338",
        "label": "natural person",
        "uri": "http://eurovoc.europa.eu/2338"
      }
    ],
    "in_force": true,
    "languages": [
      "BUL"
    ],
    "latest_consolidated_version": {
      "as_of_date": "2016-05-04",
      "celex": "02016R0679-20160504",
      "eur_lex_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02016R0679-20160504"
    },
    "legal_bases": [
      {
        "celex": "12012E016",
        "eur_lex_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12012E016"
      }
    ],
    "links": {
      "cellar": "https://publications.europa.eu/resource/celex/32016R0679",
      "eur_lex": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679",
      "eur_lex_html": "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679",
      "eur_lex_pdf": "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32016R0679",
      "national_transposition": "https://eur-lex.europa.eu/legal-content/EN/NIM/?uri=CELEX:32016R0679"
    },
    "national_measures_count": 0,
    "number": 679,
    "official_journal": {
      "collection": "OJ-L",
      "date_publication": "2016-05-04",
      "number": "119",
      "year": 2016
    },
    "repealed_by": [],
    "repeals": [
      {
        "celex": "31995L0046",
        "eur_lex_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31995L0046"
      }
    ],
    "sector": 3,
    "short_titles": [
      "gdpr, personal data, personal data protection"
    ],
    "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679",
    "subject_matters": [
      {
        "code": "ELSJ",
        "label": "Area of freedom, security and justice",
        "uri": "http://publications.europa.eu/resource/authority/subject-matter/ELSJ"
      }
    ],
    "title": "Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of...",
    "title_language": "en",
    "transposition_deadline": "2020-05-25",
    "type": "regulation",
    "type_code": "REG",
    "year": 2016
  },
  "celex": "32016R0679",
  "observed_at_ms": 1797262365536,
  "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `act.celex` | The unique CELEX identifier assigned to the legal act, such as '32016R0679'. |
| `act.eli` | The European Legislation Identifier URI pointing to the act's official journal publication. |
| `act.in_force` | Boolean flag indicating whether the legal act is currently valid and in force. |
| `act.date_document` | The formal adoption or document date in YYYY-MM-DD format. |
| `act.dates_entry_into_force[]` | Array of effective entry into force dates for the act in YYYY-MM-DD format. |
| `act.transposition_deadline` | The deadline by which member states must transpose the act into national law, in YYYY-MM-DD format, or null. |
| `act.eurovoc[].label` | Descriptive concept name categorized under the EuroVoc multilingual thesaurus. |
| `act.latest_consolidated_version.eur_lex_url` | Web link to the most recent consolidated version of the act on EUR-Lex. |
| `act.official_journal.collection` | The Official Journal series code where the act was published, such as 'OJ-L'. |
| `act.national_measures_count` | Total count of national implementation measures notified by EU member states. |

### Notes

- You must identify the act using either `celex`, a EUR-Lex `url`, or the combination of `type`, `year`, and `number`.
- Titles are returned in the language specified by the ISO 639-1 `language` parameter, defaulting to English or the URL's embedded language.
- To retrieve the raw or structured full-text content of the act, use [eur-lex/law-act-text](/apis/eur-lex/law-act-text).
- To look up the specific national measures referenced by `national_measures_count`, query [eur-lex/law-transposition](/apis/eur-lex/law-transposition).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-act.json`](../../../catalog/models/eur-lex/law-act.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-act
