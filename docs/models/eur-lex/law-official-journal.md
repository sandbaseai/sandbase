# EUR-Lex Law Official Journal API: pricing, parameters and code examples

`eur-lex/law-official-journal` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series (L or C), act-by-act OJ reference, title, ELI and EUR-Lex link, with offset pagination.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-official-journal"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-official-journal', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-official-journal", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-official-journal", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-official-journal` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted Official Journal URL instead of date/series: https://eur-lex.europa.eu/oj/daily-view/<L\|C>-series/default.html?ojDate=DDMMYYYY, or oj/direct-access.html (today).  |
| `date` | string |  | Publication date YYYY-MM-DD (default today, UTC). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `series` | string |  | L = legislation, C = information and notices.  |
| `language` | string |  | ISO 639-1 code of an official EU language for titles.  |

## Details

Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series (L or C), act-by-act OJ reference, title, ELI and EUR-Lex link, with offset pagination. A date with no issue (weekends, holidays) returns an empty list.

### When to use

Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series (L or C), act-by-act OJ reference, title, ELI and EUR-Lex link, with offset pagination. A date with no issue (weekends, holidays) returns an empty list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-official-journal" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Publication date YYYY-MM-DD (default today, UTC). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `language` | string | No | ISO 639-1 code of an official EU language for titles. |
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |
| `series` | string | No | L = legislation, C = information and notices. |
| `url` | string | No | Pasted Official Journal URL instead of date/series: https://eur-lex.europa.eu/oj/daily-view/<L/C>-series/default.html?ojDate=DDMMYYYY, or oj/direct-access.html (today). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "date": "2026-10-20",
  "limit": 100,
  "next_offset": null,
  "observed_at_ms": 1792713600000,
  "offset": 0,
  "records": [
    {
      "celex": "22026A02323",
      "eli": "http://data.europa.eu/eli/agree_internation/2026/2323/oj",
      "eur_lex_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:22026A02323",
      "oj_reference": "2026/2323",
      "series": "L",
      "title": "Agreement between the European Union and the Kingdom of Norway laying down the rules for participation of the Kingdom of Norway in the GOVSATCOM component of..."
    }
  ],
  "series": "L",
  "source_url": "https://eur-lex.europa.eu/oj/daily-view/L-series/default.html?ojDate=20102026",
  "title_language": "en"
}
```

### Notes

- Data comes from EUR-Lex through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-official-journal.json`](../../../catalog/models/eur-lex/law-official-journal.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-official-journal
