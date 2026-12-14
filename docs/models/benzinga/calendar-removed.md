# Benzinga Calendar Removed API: pricing, parameters and code examples

`benzinga/calendar-removed` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Use when you keep a copy of the ratings or M&A calendar and need to know which previously returned events have since been withdrawn, which Schedule C.10 requires you to act on.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-removed"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-removed', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/calendar-removed", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/calendar-removed", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/calendar-removed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page offset, limited to 0-100000. Set this when walking a long backlog of removals.  |
| `type` | string |  | Which calendar to read removals for: ratings for calendar/ratings rows, ma for calendar/mergers-acquisitions rows. Always set it: left unset the feed returns removals from every Benzinga calendar, most of them for…  |
| `updated` | number |  | Unix timestamp (UTC); only records updated at or after this are returned. Set this to the time of your last sync so you get just the newly withdrawn events.  |
| `pageSize` | number |  | Number of removal records to return, limit 1000.  |

## Details

This API returns a list of calendar events that Benzinga has removed or cancelled, including their unique identifiers and the source calendar type. It accepts optional parameters for calendar type, a UTC Unix timestamp to filter for recent removals, and pagination controls. Use this endpoint to identify which records should be pruned from local event caches.

### Use cases

- Purging withdrawn analyst recommendations from a local database synced with benzinga/calendar-ratings.
- Removing cancelled or retracted merger and acquisition deals from internal tracking systems.
- Running scheduled incremental syncs using a timestamp watermark to detect newly deleted events.
- Maintaining data compliance by dropping invalidated calendar entries from downstream analytics pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-removed" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset, limited to 0-100000. Set this when walking a long backlog of removals. |
| `pageSize` | number | No | Number of removal records to return, limit 1000. |
| `type` | string | No | Which calendar to read removals for: ratings for calendar/ratings rows, ma for calendar/mergers-acquisitions rows. Always set it: left unset the feed returns removals from every Benzinga calendar, most of them for calendars not published here (probed 2026-09-21, the unfiltered first page was dividends). |
| `updated` | number | No | Unix timestamp (UTC); only records updated at or after this are returned. Set this to the time of your last sync so you get just the newly withdrawn events. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "removed": [
    {
      "id": "5b5d22b5be523300016fd411",
      "type": "dividends",
      "updated": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `removed` | Array of calendar event removal and cancellation records. |
| `removed[]` | An individual record detailing a deleted calendar event. |
| `removed[].id` | Unique string identifier of the removed calendar event. |
| `removed[].type` | Source calendar category where the event was originally published, such as dividends, ratings, or ma. |
| `removed[].updated` | UTC Unix timestamp recording when the cancellation or removal occurred. |

### Notes

- Filter by the `type` parameter (e.g., `ratings` or `ma`) to target removals relevant to [benzinga/calendar-ratings](/apis/benzinga/calendar-ratings) or [benzinga/calendar-mergers-acquisitions](/apis/benzinga/calendar-mergers-acquisitions), otherwise records across all Benzinga calendars are returned.
- Pass a UTC Unix timestamp in `updated` to fetch only records cancelled at or after that point in time.
- Pagination is configured via `page` (between 0 and 100000) and `pageSize` (maximum 1000 items per call).
- This endpoint returns only removal metadata and IDs; it does not provide original event payloads.
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-removed.json`](../../../catalog/models/benzinga/calendar-removed.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-removed
