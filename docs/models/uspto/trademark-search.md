# USPTO Trademark Search API: pricing, parameters and code examples

`uspto/trademark-search` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find trademark serial numbers by mark text; for brand screening use `match: phrase` with `status` and `classes` to isolate live marks in the relevant classes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/trademark-search", "text": "firecrawl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/trademark-search', {'text': 'firecrawl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/trademark-search", {
  "text": "firecrawl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/trademark-search", sandbase.Params{
	"text": "firecrawl",
})
```

Same call via the path form: `POST /v1/api/uspto/trademark-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `from` | number |  | Zero-based offset; pass the previous page's `next_from`.  |
| `size` | number |  | Size.  |
| `text` | string | yes | Word mark text to search, e.g. `firecrawl`. Wrapping it in double quotes (`"night hand"`) defaults `match` to `phrase`; the quotes are not sent.  |
| `alive` | boolean |  | Older live/dead filter: true is `status: live`, false is `status: dead`. Prefer `status`; when both are given they must agree.  |
| `match` | string |  | `basic`: the site's basic word-mark search (phrase or any word in the mark, phrase in the pseudo mark). `phrase`: only marks whose word mark or pseudo mark contains the text as a phrase, e.g. `galaxy sports` finds…  |
| `owner` | string |  | Owner (applicant or registrant) name phrase, matched with up to two words between terms as the site's owner search does, e.g. `samsung electronics`.  |
| `status` | string |  | Status filter as the site defines it: `live` (registered or pending), `registered` (live with a registration number), `pending` (live application without one), `dead` (cancelled or abandoned), `cancelled` (dead with a…  |
| `classes` | array |  | Nice international classes; a mark matches when it lists any of them, e.g. `[41]` (education and entertainment) or `[9, 16, 41]` (books and publishing). Classes the registration has since deleted, shown as `(CANCELLED)…  |

## Details

Search US trademark applications and registrations by word mark through Trademark Search (tmsearch.uspto.gov). `match: basic` (default) is the site's basic search: the whole phrase or any of its words in the mark, plus the phrase in the pseudo mark, so a multiword text is broad. `match: phrase` (or a text in double quotes) matches only marks whose word mark or pseudo mark contains the words as one phrase. Optional filters narrow by status (live, registered, pending, dead, cancelled, abandoned), Nice class and owner name, the same filters the site offers. One page of hits with serial number, registration number, status, owner, dates, classes and goods/services.

### When to use

Find trademark serial numbers by mark text; for brand screening use `match: phrase` with `status` and `classes` to isolate live marks in the relevant classes. Pass `hits[].serial_number` to `trademark_status` or `assignments`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/trademark-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "firecrawl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `alive` | boolean | No | Older live/dead filter: true is `status: live`, false is `status: dead`. Prefer `status`; when both are given they must agree. |
| `classes` | array<number> | No | Nice international classes; a mark matches when it lists any of them, e.g. `[41]` (education and entertainment) or `[9, 16, 41]` (books and publishing). Classes the registration has since deleted, shown as `(CANCELLED) IC 041`, still match, as on the site. |
| `from` | number | No | Zero-based offset; pass the previous page's `next_from`. |
| `match` | string | No | `basic`: the site's basic word-mark search (phrase or any word in the mark, phrase in the pseudo mark). `phrase`: only marks whose word mark or pseudo mark contains the text as a phrase, e.g. `galaxy sports` finds GALAXY SPORTS but not SPORTS GALAXY. Default: `phrase` for a quoted text, else `basic`. |
| `owner` | string | No | Owner (applicant or registrant) name phrase, matched with up to two words between terms as the site's owner search does, e.g. `samsung electronics`. |
| `size` | number | No | Size. |
| `status` | string | No | Status filter as the site defines it: `live` (registered or pending), `registered` (live with a registration number), `pending` (live application without one), `dead` (cancelled or abandoned), `cancelled` (dead with a cancellation date), `abandoned` (dead with an abandonment date). Omitted: all. |
| `text` | string | Yes | Word mark text to search, e.g. `firecrawl`. Wrapping it in double quotes (`"night hand"`) defaults `match` to `phrase`; the quotes are not sent. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alive_counts": {
    "dead": 0,
    "live": 1
  },
  "count": 1,
  "from": 0,
  "hits": [
    {
      "abandon_date": null,
      "alive": true,
      "attorney": "Emiah Youman",
      "cancel_date": null,
      "current_basis": [
        "1a"
      ],
      "drawing_code": "4",
      "filed_date": "2025-08-28T00:00:00",
      "goods_and_services": [
        "IC 042: Application service provider featuring application programming interface (API) software; Application service provider featuring application programmi..."
      ],
      "international_classes": [
        "IC 042"
      ],
      "mark_image_url": "https://tmcms-docs.uspto.gov/cases/99363167/mark/large.png",
      "mark_types": [
        "SERVICE MARK"
      ],
      "owner_names": [
        "Sideguide Technologies, Inc. (CORPORATION; Delaware, USA)"
      ],
      "pseudo_marks": [
        "FIRE CRAWL"
      ],
      "registered": true,
      "registration_date": "2026-04-07",
      "registration_number": "8203243",
      "serial_number": "99363167",
      "source_url": "https://tmsearch.uspto.gov/search/search-results/99363167",
      "status_code": 700,
      "status_description": "REGISTERED",
      "us_classes": [
        "100 101."
      ],
      "wordmark": "FIRECRAWL"
    }
  ],
  "match": "basic",
  "next_from": null,
  "observed_at_ms": 1797128329398,
  "source_url": "https://tmsearch.uspto.gov/search/search-results?q=firecrawl",
  "text": "firecrawl",
  "total": 1,
  "total_relation": "eq"
}
```

### Notes

- Data comes from USPTO through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/trademark-search.json`](../../../catalog/models/uspto/trademark-search.json) · Store page: https://www.sandbase.ai/model/uspto/trademark-search
