# Benzinga Calendar Mergers Acquisitions API: pricing, parameters and code examples

`benzinga/calendar-mergers-acquisitions` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for who is buying whom, at what price, and whether the deal is pending or closed.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-mergers-acquisitions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-mergers-acquisitions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/calendar-mergers-acquisitions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/calendar-mergers-acquisitions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/calendar-mergers-acquisitions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Zero-based page offset, capped at 100000. Prefer narrowing by date over paging deep.  |
| `pagesize` | number |  | Number of records to return, limit 1000.  |
| `parameters[date]` | string |  | A single date, YYYY-MM-DD, as shorthand when date_from and date_to would be the same. Leave unset to get the latest deals.  |
| `parameters[date_to]` | string |  | Latest date, YYYY-MM-DD, interpreted against date_sort.  |
| `parameters[tickers]` | string |  | Comma-separated ticker symbols, maximum 50. Set this when the caller asks whether a named company is acquiring or being acquired.  |
| `parameters[updated]` | number |  | Unix timestamp in UTC; returns only records updated at or after it. Set this when polling for changes since a previous call.  |
| `parameters[date_from]` | string |  | Earliest date, YYYY-MM-DD, interpreted against date_sort.  |
| `parameters[date_sort]` | string |  | Which deal date to sort on. Use announced for a chronology of new deals, expected for pending closes, or completed for deals that have closed.  |
| `parameters[importance]` | number |  | Minimum importance level, matched as greater than or equal to the value given. Raise it when the caller only wants large or notable deals.  |

## Details

Merger and acquisition deals with both sides of the transaction, the deal size and terms, and its announced, expected and completed dates.

### When to use

Use for who is buying whom, at what price, and whether the deal is pending or closed. For the coverage and commentary around a deal use news/search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-mergers-acquisitions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `parameters[tickers]` | string | No | Comma-separated ticker symbols, maximum 50. Set this when the caller asks whether a named company is acquiring or being acquired. |
| `parameters[date]` | string | No | A single date, YYYY-MM-DD, as shorthand when date_from and date_to would be the same. Leave unset to get the latest deals. |
| `parameters[date_from]` | string | No | Earliest date, YYYY-MM-DD, interpreted against date_sort. |
| `parameters[date_to]` | string | No | Latest date, YYYY-MM-DD, interpreted against date_sort. |
| `parameters[date_sort]` | string | No | Which deal date to sort on. Use announced for a chronology of new deals, expected for pending closes, or completed for deals that have closed. |
| `parameters[importance]` | number | No | Minimum importance level, matched as greater than or equal to the value given. Raise it when the caller only wants large or notable deals. |
| `parameters[updated]` | number | No | Unix timestamp in UTC; returns only records updated at or after it. Set this when polling for changes since a previous call. |
| `page` | number | No | Zero-based page offset, capped at 100000. Prefer narrowing by date over paging deep. |
| `pagesize` | number | No | Number of records to return, limit 1000. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ma": [
    {
      "id": "<id>",
      "date": "<date>",
      "date_expected": "<date_expected>",
      "date_completed": "<date_completed>",
      "deal_status": "<deal_status>",
      "deal_type": "<deal_type>",
      "deal_size": "<deal_size>",
      "deal_payment_type": "<deal_payment_type>",
      "deal_terms_extra": "<deal_terms_extra>",
      "currency": "<currency>",
      "acquirer_name": "<acquirer_name>",
      "acquirer_ticker": "<acquirer_ticker>",
      "acquirer_exchange": "<acquirer_exchange>",
      "acquirer_cusip": "<acquirer_cusip>",
      "acquirer_isin": "<acquirer_isin>",
      "target_name": "<target_name>",
      "target_ticker": "<target_ticker>",
      "target_exchange": "<target_exchange>",
      "importance": 0,
      "notes": "<notes>",
      "updated": 0
    }
  ]
}
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-mergers-acquisitions.json`](../../../catalog/models/benzinga/calendar-mergers-acquisitions.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-mergers-acquisitions
