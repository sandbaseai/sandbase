# INPI Search Designs API: pricing, parameters and code examples

`inpi/search-designs` · data API · INPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find designs by product name or applicant; chain `items[].id` into get_design.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/search-designs", "q": "chaise"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('inpi/search-designs', {'q': 'chaise'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("inpi/search-designs", {
  "q": "chaise"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "inpi/search-designs", sandbase.Params{
	"q": "chaise",
})
```

Same call via the path form: `POST /v1/api/inpi/search-designs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Q.  |
| `page` | number |  | 1-based page; page * per_page must stay within the source's 10000-hit window.  |
| `sort` | string |  | Sort.  |
| `order` | string |  | Sort direction; defaults to desc for date sorts and asc otherwise.  |
| `offices` | array |  | Offices.  |
| `per_page` | number |  | Hits per page (the site's own choices are 20, 50, 100).  |
| `locarno_classes` | array |  | Locarno class (03) or subclass (0301) numbers.  |

## Details

Search industrial designs (dessins et modèles) on data.inpi.fr: French registrations (FR) and Hague international designs (WO). Full text over titles and applicants; filter by Locarno class and office; sort by relevance, filing date or title.

### When to use

Find designs by product name or applicant; chain `items[].id` into get_design.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/inpi/search-designs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "chaise"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `locarno_classes` | array<string> | No | Locarno class (03) or subclass (0301) numbers. |
| `offices` | array<string> | No | Offices. |
| `order` | string | No | Sort direction; defaults to desc for date sorts and asc otherwise. |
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
      "applicants": [
        {
          "city": null,
          "country": "FR-34750",
          "identifier": null,
          "name": "D'ARTA SARL STE ATELIERS"
        }
      ],
      "application_date": "1993-08-31",
      "application_number": "934448",
      "design_reference": "002",
      "designs_in_application": "3",
      "expiry_date": "2018-08-31",
      "id": "FR934448-002",
      "locarno_classes": [
        "0601"
      ],
      "office": "FR",
      "publication_date": "1993-12-31",
      "publication_identifier": "1993-12",
      "registration_number": "934448",
      "representatives": [
        {
          "city": null,
          "country": null,
          "identifier": null,
          "name": "SCP BOURDIN DE PIN GROLIER ISABELLE"
        }
      ],
      "status": "Registered",
      "title": "CHAISE",
      "url": "https://data.inpi.fr/dessins_modeles/FR934448-002",
      "views": [
        {
          "number": "348578",
          "title": "Reproduction 2.1 : CHAISE"
        }
      ]
    }
  ],
  "kind": "design",
  "last_update": {
    "fr": "2026-12-04T04:49:19Z",
    "wo": "2026-12-11T04:37:22Z"
  },
  "next_page": 2,
  "observed_at_ms": 1797167790066,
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
Machine-readable: [`catalog/models/inpi/search-designs.json`](../../../catalog/models/inpi/search-designs.json) · Store page: https://www.sandbase.ai/model/inpi/search-designs
