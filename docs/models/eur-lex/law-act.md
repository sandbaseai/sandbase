# EUR-Lex Law Act API: pricing, parameters and code examples

`eur-lex/law-act` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Metadata record for one EU legal act identified by CELEX number or by type/year/number (e.g.

## Pricing

- **$0.01 per call** (USD)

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

Metadata record for one EU legal act identified by CELEX number or by type/year/number (e.g. directive 2019/1937): official title, ELI, in-force flag, dates (document, signature, entry into force, end of validity, transposition deadline), Official Journal reference, authors, subject matters, EuroVoc descriptors, legal bases, repeal/amendment relations, consolidated versions, available languages, count of notified national measures, and EUR-Lex links.

### When to use

Metadata record for one EU legal act identified by CELEX number or by type/year/number (e.g. directive 2019/1937): official title, ELI, in-force flag, dates (document, signature, entry into force, end of validity, transposition deadline), Official Journal reference, authors, subject matters, EuroVoc descriptors, legal bases, repeal/amendment relations, consolidated versions, available languages, count of notified national measures, and EUR-Lex links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-act" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "da64b3477dde2a2c3161403dd0d485718bcbbecfe079675d627c3172e7b49839",
      "capability": "law/act",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: invalid input: give `celex` (e.g. 32016R0679), all of `type`, `year` and `number` (e.g. directive 2019/1937), or a...",
        "status": 400
      },
      "feedbackRef": "aZZWc1c3omH",
      "feedbackToken": "v1.WyJkYTY0YjM0NzdkZGUyYTJjMzE2MTQwM2RkMGQ0ODU3MThiY2JiZWNmZTA3OTY3NWQ2MjdjMzE3MmU3YjQ5ODM5IiwiZXUtaW5zdGl0dXRpb25zLWxhdy1ldXItbGV4LW9mZmljaWFsIiwibGF3L2FjdC...",
      "provider": "eu-institutions-law-eur-lex-official",
      "providerRequestId": "87cd093e-3bb3-41bd-bcc5-bcf7334d1b18",
      "workflowRunId": "87cd093e-3bb3-41bd-bcc5-bcf7334d1b18"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from EUR-Lex through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-act.json`](../../../catalog/models/eur-lex/law-act.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-act
