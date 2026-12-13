# BidNet Search Solicitations API: pricing, parameters and code examples

`bidnet/search-solicitations` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find solicitations by keyword, state or category; pass a row's `id` and `kind` (or `detail_url`) to `get_solicitation`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/search-solicitations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/search-solicitations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/search-solicitations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/search-solicitations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bidnet/search-solicitations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 25 rows.  |
| `status` | string |  | `open` (default) searches current bids; `closed` searches the historical archive.  |
| `sort_by` | string |  | Sort by.  |
| `keywords` | string |  | Free-text keywords matched against the notice title and description.  |
| `category_id` | number |  | NAICS-sector category id from `list_categories` (Construction 320204, Utilities 320179).  |
| `location_id` | number |  | State / territory id from `list_locations` (Colorado 49, California 43, Alabama 19).  |
| `content_group` | string |  | Restrict to bids published by BidNet member agencies, aggregated state & local notices, or federal notices.  |
| `sort_direction` | string |  | Uppercase only; the site answers HTTP 400 to lowercase values.  |

## Details

Search BidNet Direct's open or closed solicitations through the public search controller (`/public/solicitations/{open|closed}`). Filters: `keywords`, `location_id` (state id from `list_locations`, e.g. 49 Colorado), `category_id` (NAICS-sector id from `list_categories`, e.g. 320204 Construction), `content_group` (member_agency | state_local | federal), `publish_date` (HOURS_24 | WEEK_1), `sort_by` and `sort_direction`. Pages hold 25 rows (the site ignores a page size); `page` selects one, `next_page` and the continuation say whether more follow. Each row carries the kind (`solicitation` = BidNet-hosted, 10-digit reference number; `notice` = aggregated statewide/federal notice, 12-digit id), title, state, content group, publication and closing dates and the detail URL `get_solicitation` accepts. A filter combination with no matches is a valid empty page with `total_results: 0`.

### When to use

Find solicitations by keyword, state or category; pass a row's `id` and `kind` (or `detail_url`) to `get_solicitation`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/search-solicitations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | number | No | NAICS-sector category id from `list_categories` (Construction 320204, Utilities 320179). |
| `content_group` | string | No | Restrict to bids published by BidNet member agencies, aggregated state & local notices, or federal notices. |
| `keywords` | string | No | Free-text keywords matched against the notice title and description. |
| `location_id` | number | No | State / territory id from `list_locations` (Colorado 49, California 43, Alabama 19). |
| `page` | number | No | 1-based page of 25 rows. |
| `sort_by` | string | No | Sort by. |
| `sort_direction` | string | No | Uppercase only; the site answers HTTP 400 to lowercase values. |
| `status` | string | No | `open` (default) searches current bids; `closed` searches the historical archive. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 25,
  "keywords": "water",
  "next_page": 2,
  "observed_at_ms": 1791632029124,
  "page": 1,
  "page_count": 2,
  "results": [
    {
      "closing_date": "2026-10-13",
      "detail_url": "https://www.bidnetdirect.com/colorado/solicitations/open-bids/Water-Treatment-Plant-Lab-Admin-Expansion/0000435555?origin=0",
      "group": "Member Agency Bids",
      "id": "0000435555",
      "internal_id": "9622249960",
      "kind": "solicitation",
      "location": "Colorado",
      "publication_date": "2026-09-04",
      "state_slug": "colorado",
      "time_remaining": "3 day(s) left",
      "title": "Water Treatment Plant: Lab & Admin Expansion"
    }
  ],
  "source_url": "https://www.bidnetdirect.com/public/solicitations/open?keywords=water&location=49&category=320204&sortBy=closingDate&sortDirection=ASC&pageNumber=1",
  "status": "open",
  "total_results": 37
}
```

### Notes

- Data comes from BidNet through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/search-solicitations.json`](../../../catalog/models/bidnet/search-solicitations.json) · Store page: https://www.sandbase.ai/model/bidnet/search-solicitations
