# EUR-Lex Law Transposition API: pricing, parameters and code examples

`eur-lex/law-transposition` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals with first/last measure dates, and a paginated list of the measures themselves…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-transposition"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-transposition', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-transposition", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-transposition", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-transposition` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Type.  |
| `year` | number |  | Year.  |
| `celex` | string |  | Celex.  |
| `limit` | number |  | Limit.  |
| `number` | number |  | Number.  |
| `offset` | number |  | Offset.  |
| `country` | string |  | EU/EEA Member State, ISO 3166-1 alpha-2 (DE, FR, ...).  |

## Details

National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals with first/last measure dates, and a paginated list of the measures themselves (national title, act type, dates, national gazette reference, Commission MNE reference, national URL). Optional `country` filter (ISO alpha-2). Regulations have no transposition measures and return an explanatory warning.

### When to use

National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals with first/last measure dates, and a paginated list of the measures themselves (national title, act type, dates, national gazette reference, Commission MNE reference, national URL). Optional `country` filter (ISO alpha-2). Regulations have no transposition measures and return an explanatory warning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-transposition" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `celex` | string | No | Celex. |
| `country` | string | No | EU/EEA Member State, ISO 3166-1 alpha-2 (DE, FR, ...). |
| `limit` | number | No | Limit. |
| `number` | number | No | Number. |
| `offset` | number | No | Offset. |
| `type` | string | No | Type. |
| `year` | number | No | Year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "52de0851952da6fb4fc2e45043f8e2947fccad49fa01f7278bb57a5e674bb223",
      "capability": "law/transposition",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: invalid input: give `celex` (e.g. 32016R0679), all of `type`, `year` and `number` (e.g. directive 2019/1937), or a...",
        "status": 400
      },
      "feedbackRef": "aLUBYiWHXQI",
      "feedbackToken": "v1.WyI1MmRlMDg1MTk1MmRhNmZiNGZjMmU0NTA0M2Y4ZTI5NDdmY2NhZDQ5ZmEwMWY3Mjc4YmI1N2E1ZTY3NGJiMjIzIiwiZXUtaW5zdGl0dXRpb25zLWxhdy1ldXItbGV4LW9mZmljaWFsIiwibGF3L3RyYW...",
      "provider": "eu-institutions-law-eur-lex-official",
      "providerRequestId": "eb030964-0937-4193-b8d0-2190e183df87",
      "workflowRunId": "eb030964-0937-4193-b8d0-2190e183df87"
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
Machine-readable: [`catalog/models/eur-lex/law-transposition.json`](../../../catalog/models/eur-lex/law-transposition.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-transposition
