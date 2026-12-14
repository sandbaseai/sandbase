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

Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the Publications Office (Cellar) xhtml manifestation, or the legacy html one for acts published before ~2004: plain text with line breaks, character count, and an article-by-article split (number, heading, text). `format` tells which manifestation was used. Text longer than `max_chars` is truncated with `truncated: true`; acts that exist only as PDF/Formex return an error. max_chars bounds both text and article excerpts; char_count and article_count describe the full source. Oversized serialized responses fail with a request to lower max_chars.

### When to use

Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the Publications Office (Cellar) xhtml manifestation, or the legacy html one for acts published before ~2004: plain text with line breaks, character count, and an article-by-article split (number, heading, text). `format` tells which manifestation was used. Text longer than `max_chars` is truncated with `truncated: true`; acts that exist only as PDF/Formex return an error. max_chars bounds both text and article excerpts; char_count and article_count describe the full source. Oversized serialized responses fail with a request to lower max_chars.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-act-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "article_count": 42,
  "articles": [],
  "celex": "32004L0038",
  "char_count": 58592,
  "first_line": "Official Journal of the European Communities",
  "format": "xhtml",
  "language": "en",
  "manifestation_url": "http://publications.europa.eu/resource/cellar/a1435737-300a-4760-8462-03db75b27caa.0004.04/DOC_1",
  "observed_at_ms": 1789440330657,
  "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32004L0038",
  "text": "30.4.2004\n\nEN\n\nOfficial Journal of the European Communities\n\nL 158/77\n\nDIRECTIVE 2004/38/EC OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL\n\nof 29 April 2004\n\n...",
  "truncated": true
}
```

### Notes

- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-act-text.json`](../../../catalog/models/eur-lex/law-act-text.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-act-text
