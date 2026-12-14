# EUR-Lex Law Act Text API: pricing, parameters and code examples

`eur-lex/law-act-text` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the Publications Office (Cellar) xhtml manifestation, or the legacy html one for acts published before ~2004: plain…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-act-text"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-act-text', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-act-text", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-act-text", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-act-text` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted EUR-Lex act URL instead of `celex` or `type`/`year`/`number`: legal-content/<LANG>/TXT\|ALL/?uri=CELEX:<celex>, LexUriServ.do?uri=CELEX:<celex>, or /eli/<reg\|dir\|dec>/<year>/<number>/oj[/<lang>]. Its language is…  |
| `type` | string |  | Type.  |
| `year` | number |  | Year.  |
| `celex` | string |  | Celex.  |
| `number` | number |  | Number.  |
| `language` | string |  | Language.  |
| `max_chars` | number |  | Cap on the returned plain text.  |

## Details

This API retrieves the full text and article-by-article breakdown of an EU legal act in an official language. It accepts a CELEX identifier, a document type with year and number, or a direct EUR-Lex URL. It extracts text from official XHTML or legacy HTML manifestations and flags if content was truncated.

### Use cases

- Extracting individual articles from an EU directive or regulation for compliance mapping.
- Comparing statutory provisions across different official EU language editions.
- Ingesting the plain text of legal acts into search indexes or natural language processing pipelines.
- Retrieving article headings and numbers to build structured legal navigation trees.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-act-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"celex": "32016R0679"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `celex` | string | No | Celex. |
| `language` | string | No | Language. |
| `max_chars` | number | No | Cap on the returned plain text. |
| `number` | number | No | Number. |
| `type` | string | No | Type. |
| `url` | string | No | Pasted EUR-Lex act URL instead of `celex` or `type`/`year`/`number`: legal-content/<LANG>/TXT/ALL/?uri=CELEX:<celex>, LexUriServ.do?uri=CELEX:<celex>, or /eli/<reg/dir/dec>/<year>/<number>/oj[/<lang>]. Its language is used unless `language` is given. |
| `year` | number | No | Year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "article_count": 99,
  "articles": [
    {
      "heading": "Subject-matter and objectives",
      "number": "1",
      "text": "1. This Regulation lays down rules relating to the protection of natural persons with regard to the processing of personal data and rules relating to the fre..."
    }
  ],
  "celex": "32016R0679",
  "char_count": 352335,
  "first_line": "Official Journal of the European Union",
  "format": "xhtml",
  "language": "en",
  "manifestation_url": "http://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1",
  "observed_at_ms": 1797262373344,
  "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679",
  "text": "4.5.2016\n\nEN\n\nOfficial Journal of the European Union\n\nL 119/1\n\nREGULATION (EU) 2016/679 OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL\n\nof 27 April 2016\n\non t...",
  "truncated": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `article_count` | Total count of articles identified within the full document. |
| `articles[]` | List of individual parsed articles contained in the legal act. |
| `articles[].number` | Article identifier as a string, such as '1'. |
| `articles[].heading` | Title or subject heading of the specific article. |
| `articles[].text` | Extracted text content for the individual article. |
| `celex` | The unique CELEX identifier of the legal act. |
| `char_count` | Total character length of the full source text prior to any truncation. |
| `format` | The source document format used to parse the content, such as 'xhtml'. |
| `text` | Plain text of the legal act including line breaks. |
| `truncated` | Boolean flag indicating whether the returned text was truncated by max_chars. |

### Notes

- Legal acts available only in PDF or Formex formats cannot be parsed and will return an error.
- Setting `max_chars` caps the length of both `text` and article extracts, though `char_count` and `article_count` always reflect the complete document.
- Acts can be located via [eur-lex/law-search](/apis/eur-lex/law-search) or inspected for metadata using [eur-lex/law-act](/apis/eur-lex/law-act).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-act-text.json`](../../../catalog/models/eur-lex/law-act-text.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-act-text
