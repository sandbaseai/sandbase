# USPTO Trademark Search API: pricing, parameters and code examples

`uspto/trademark-search` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find trademark serial numbers by mark text; for brand screening use `match: phrase` with `status` and `classes` to isolate live marks in the relevant classes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/trademark-search", "text": "galaxy sports"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/trademark-search', {'text': 'galaxy sports'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/trademark-search", {
  "text": "galaxy sports"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/trademark-search", sandbase.Params{
	"text": "galaxy sports",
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

This API queries the USPTO Trademark Search database for US trademark applications and registrations matching a target word mark. It requires a search string and accepts optional filters for registration status, international Nice classes, and owner name. Responses include aggregate counts alongside a paginated list of matching records with filing dates, owner details, goods/services descriptions, and serial numbers.

### Use cases

- Screening proposed brand and product names against active trademarks in specific Nice classes.
- Retrieving trademark serial numbers to fetch detailed prosecution histories via the trademark status endpoint.
- Monitoring new trademark applications filed by specific competitors or registrants.
- Verifying whether a dead trademark was officially abandoned or cancelled.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/trademark-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "galaxy sports"}'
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
    "dead": 16966,
    "live": 5536
  },
  "count": 25,
  "from": 0,
  "hits": [
    {
      "abandon_date": null,
      "alive": true,
      "attorney": "CAMERON H CALL",
      "cancel_date": null,
      "current_basis": [
        "1a"
      ],
      "drawing_code": "4",
      "filed_date": "2026-10-26T00:00:00",
      "goods_and_services": [
        "IC 041: Arranging and conducting youth sports programs; Arranging and conducting youth sports programs in the field of soccer; Arranging and conducting youth..."
      ],
      "international_classes": [
        "IC 041"
      ],
      "mark_image_url": "https://tmcms-docs.uspto.gov/cases/50181686/mark/large.png",
      "mark_types": [
        "SERVICE MARK"
      ],
      "owner_names": [
        "Galaxy Sports FLA, LLC (LIMITED LIABILITY COMPANY; Florida, USA)"
      ],
      "pseudo_marks": [],
      "registered": false,
      "registration_date": null,
      "registration_number": null,
      "serial_number": "50181686",
      "source_url": "https://tmsearch.uspto.gov/search/search-results/50181686",
      "status_code": 630,
      "status_description": "NEW APPLICATION - RECORD INITIALIZED NOT ASSIGNED TO EXAMINER",
      "us_classes": [
        "100 101 107."
      ],
      "wordmark": "GALAXY SPORTS"
    }
  ],
  "match": "basic",
  "next_from": 25,
  "observed_at_ms": 1797184396720,
  "source_url": "https://tmsearch.uspto.gov/search/search-results?q=galaxy%20sports",
  "text": "galaxy sports",
  "total": 22502,
  "total_relation": "eq"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | The total number of trademark records matching the query parameters. |
| `alive_counts.live` | The count of matching trademark records currently in live status (registered or pending). |
| `alive_counts.dead` | The count of matching trademark records in dead status (abandoned or cancelled). |
| `next_from` | The zero-based offset value to pass into the `from` parameter for the next page of results. |
| `hits[].serial_number` | The unique eight-digit USPTO application serial number assigned to the mark. |
| `hits[].wordmark` | The text of the word mark as filed or registered. |
| `hits[].alive` | Whether the trademark application or registration is currently active (`true`) or inactive (`false`). |
| `hits[].status_description` | The USPTO status description indicating the current administrative or legal stage of the record. |
| `hits[].international_classes` | List of international Nice classification codes associated with the mark's goods or services. |
| `hits[].goods_and_services` | Descriptions of the specific commercial goods and services covered by the trademark filing. |

### Notes

- By default, `match: "basic"` searches for the entire phrase or any individual word; wrap the search string in quotes or set `match: "phrase"` to restrict results to the exact phrase sequence.
- Pagination is controlled using the `from` and `size` parameters; pass the returned `next_from` value into `from` to retrieve the next page.
- Obtain the `hits[].serial_number` from the results to look up complete prosecution milestones with [uspto/trademark-status](/apis/uspto/trademark-status) or record ownership transfers with [uspto/assignments](/apis/uspto/assignments).
- Data comes from USPTO and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/trademark-search.json`](../../../catalog/models/uspto/trademark-search.json) · Store page: https://www.sandbase.ai/model/uspto/trademark-search
