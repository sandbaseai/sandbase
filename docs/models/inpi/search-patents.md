# INPI Search Patents API: pricing, parameters and code examples

`inpi/search-patents` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find patents by keyword, applicant or inventor; chain `items[].id` into get_patent.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/search-patents", "q": "batterie"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/search-patents', {'q': 'batterie'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/search-patents", {
  "q": "batterie"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/search-patents", sandbase.Params{
	"q": "batterie",
})
```

Same call via the path form: `POST /v1/api/inpi/search-patents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Q.  |
| `page` | number |  | 1-based page; page * per_page must stay within the source's 10000-hit window.  |
| `sort` | string |  | Sort.  |
| `order` | string |  | Sort direction; defaults to desc for date sorts and asc otherwise.  |
| `origins` | array |  | Origins.  |
| `per_page` | number |  | Hits per page (the site's own choices are 20, 50, 100).  |

## Details

Search patents published in France on data.inpi.fr: French national filings (FR), European patents designating France (EP), PCT applications (WO) and supplementary protection certificates (CCP). Full text over titles, abstracts, applicants and inventors; filter by origin; sort by relevance, publication date or title.

### When to use

Find patents by keyword, applicant or inventor; chain `items[].id` into get_patent.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/search-patents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "batterie"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `order` | string | No | Sort direction; defaults to desc for date sorts and asc otherwise. |
| `origins` | array<string> | No | Origins. |
| `page` | number | No | 1-based page; page * per_page must stay within the source's 10000-hit window. |
| `per_page` | number | No | Hits per page (the site's own choices are 20, 50, 100). |
| `q` | string | Yes | Q. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "items": [
    {
      "abstract": "Batterie.\nElle comprend un boîtier, une borne pénétrant par une ouverture dans le boîtier, un joint d'étanchéité entourant la borne de manière à être en cont...",
      "applicants": [
        {
          "city": null,
          "country": "US",
          "identifier": null,
          "name": "HONEYWELL INC"
        }
      ],
      "application": {
        "country": "FR",
        "date": "1977-12-09",
        "kind": "A",
        "number": "7737273"
      },
      "filing_language": "fr",
      "id": "FR2373884",
      "inventors": [],
      "ipc_classes": [
        "H01M 50/172"
      ],
      "origin": "FR",
      "priority_claims": [
        {
          "country": "US",
          "date": "1976-12-13",
          "kind": "A",
          "number": "74995076"
        }
      ],
      "publication": {
        "country": "FR",
        "date": "1978-07-07",
        "kind": "A1",
        "number": "2373884"
      },
      "title": "BATTERIE",
      "url": "https://data.inpi.fr/brevets/FR2373884"
    }
  ],
  "kind": "patent",
  "last_update": {
    "ccp": "2026-12-11T04:23:58Z",
    "eu": "2026-12-11T04:13:14Z",
    "fr": "2026-12-11T04:01:02Z",
    "wo": "2026-12-11T04:23:57Z"
  },
  "next_page": 2,
  "observed_at_ms": 1797167789617,
  "page": 1,
  "per_page": 20,
  "source": "data.inpi.fr",
  "total": 10000,
  "total_relation": "gte"
}
```

### Notes

- Data comes from INPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/inpi/search-patents.json`](../../../catalog/models/inpi/search-patents.json) · Store page: https://www.sandbase.ai/model/inpi/search-patents
