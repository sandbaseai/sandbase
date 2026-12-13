# EUR-Lex Law Act Text API: pricing, parameters and code examples

`eur-lex/law-act-text` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full text of one EU legal act (by CELEX or type/year/number) in a chosen official language, taken from the Publications Office (Cellar) xhtml manifestation, or the legacy html one for acts published before ~2004: plain…

## Pricing

- **$0.01 per call** (USD)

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

This API retrieves the full text and article-by-article breakdown of an EU legal act in an official language of choice. Requests require act identification via a CELEX number, a EUR-Lex URL, or the combination of act type, year, and number. It parses HTML and XHTML manifestations to return plain text with line breaks, character counts, and article headings.

### Use cases

- Extract specific article texts from EU directives or regulations for regulatory compliance mapping.
- Ingest standardized, plain-text EU legislation into NLP and search indexing workflows.
- Retrieve legislation text in specific official EU languages for multilingual legal analysis.
- Verify the official numbering and section contents of enacted EU laws.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3d70b6052eeb2757c39848a42e1dc61ed60daf2f2feadc375026a0743b1ea00e",
      "capability": "law/act_text",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: invalid input: give `celex` (e.g. 32016R0679), all of `type`, `year` and `number` (e.g. directive 2019/1937), or a...",
        "status": 400
      },
      "feedbackRef": "aR8fxXqAByD",
      "feedbackToken": "v1.WyIzZDcwYjYwNTJlZWIyNzU3YzM5ODQ4YTQyZTFkYzYxZWQ2MGRhZjJmMmZlYWRjMzc1MDI2YTA3NDNiMWVhMDBlIiwiZXUtaW5zdGl0dXRpb25zLWxhdy1ldXItbGV4LW9mZmljaWFsIiwibGF3L2FjdF...",
      "provider": "eu-institutions-law-eur-lex-official",
      "providerRequestId": "4f262279-e845-4ef1-93f7-43ced90099f0",
      "workflowRunId": "4f262279-e845-4ef1-93f7-43ced90099f0"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique identifier assigned to the internal workflow execution. |
| `alexandria[].capability` | The specific capability executed, such as law/act_text. |
| `alexandria[].error.code` | Machine-readable string identifying the error category, such as invalid_option. |
| `alexandria[].error.message` | Human-readable description explaining why the input was rejected or failed. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].provider` | The upstream legal data provider system that processed the request. |
| `alexandria[].workflowRunId` | Unique tracking ID for the individual workflow execution run. |

### Notes

- To target an act, you must supply either `celex`, a EUR-Lex `url`, or all three of `type`, `year`, and `number`.
- Large acts can be capped with `max_chars`; acts that only exist in PDF or Formex format cannot be parsed and return an error.
- For metadata and bibliographic relationships instead of raw full text, see [eur-lex/law-act](/apis/eur-lex/law-act), or search for documents using [eur-lex/law-search](/apis/eur-lex/law-search).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-act-text.json`](../../../catalog/models/eur-lex/law-act-text.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-act-text
