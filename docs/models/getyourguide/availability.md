# GetYourGuide Availability API: pricing, parameters and code examples

`getyourguide/availability` · data API · GetYourGuide · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/getyourguide.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=getyourguide%2Favailability#inspect)

**Price:** variable (reference: $0.006) · **Modes:** sync

A price, start time or meeting point for a specific date and group.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=getyourguide%2Favailability#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=getyourguide%2Favailability#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "getyourguide/availability", "date": "2027-09-15", "participants": [{"count": 2, "category": "Adult"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('getyourguide/availability', {'date': '2027-09-15', 'participants': [{'count': 2, 'category': 'Adult'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("getyourguide/availability", {
  "date": "2027-09-15",
  "participants": [
    {
      "count": 2,
      "category": "Adult"
    }
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "getyourguide/availability", sandbase.Params{
		"date": "2027-09-15",
		"participants": []any{map[string]any{
			"count": 2,
			"category": "Adult",
		}},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/getyourguide/availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Activity page on www.getyourguide.com, e.g. https://www.getyourguide.com/rome-l33/colosseum-roman-forum-palatine-hill-guided-tour-t195566/. Give this or activity_id.  |
| `date` | string | yes | Activity date, YYYY-MM-DD, today or later. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `currency` | string |  | Three-letter currency code for prices, e.g. EUR. Default USD. Pattern: ^[A-Z]{3}$.  |
| `language` | string |  | Guide language code offered by the activity, e.g. de. Default: the one GetYourGuide preselects, returned as language.  |
| `activity_id` | number |  | Number after -t in an activity URL, e.g. 195566.  |
| `participants` | array | yes | The whole party, each category once, e.g. [{"category": "Adult", "count": 2}, {"category": "Child", "count": 1}].  |

## Details

Check one GetYourGuide activity on one date for a party: every option with its start times, total price and price per category, language, cancellation deadline, meeting point and pickup. Options that cannot be booked come back as available: false with their next date. An unknown category or language is an error that lists the valid ones, never a price for someone else. Does not book.

### When to use

A price, start time or meeting point for a specific date and group. Options are listed for one language at a time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/getyourguide/availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2027-09-15", "participants": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_id` | number | No | Number after -t in an activity URL, e.g. 195566. |
| `currency` | string | No | Three-letter currency code for prices, e.g. EUR. Default USD. Pattern: ^[A-Z]{3}$. |
| `date` | string | Yes | Activity date, YYYY-MM-DD, today or later. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `language` | string | No | Guide language code offered by the activity, e.g. de. Default: the one GetYourGuide preselects, returned as language. |
| `participants` | array<string> | Yes | The whole party, each category once, e.g. [{"category": "Adult", "count": 2}, {"category": "Child", "count": 1}]. |
| `url` | string | No | Activity page on www.getyourguide.com, e.g. https://www.getyourguide.com/rome-l33/colosseum-roman-forum-palatine-hill-guided-tour-t195566/. Give this or activity_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "activity_id": 195566,
  "available": true,
  "calendar_through": "2027-12-23",
  "currency": "USD",
  "date": "2027-09-15",
  "language": {
    "code": "en",
    "name": "English"
  },
  "languages": [
    {
      "code": "en",
      "name": "English"
    }
  ],
  "next_dates": [
    "2027-09-16"
  ],
  "observed_at_ms": 1798166400000,
  "options": [
    {
      "available": true,
      "description": "Explore Ancient Rome with an expert guide and timed entry. Unlock the stories behind its most iconic landmarks. The easiest way to dive into Rome’s rich hist...",
      "details": [
        "Guide: English"
      ],
      "language": "en",
      "meeting_point": "Via della Polveriera, 13, 00184 Roma RM, Italy",
      "next_available_date": null,
      "option_id": 738568,
      "pickup": null,
      "start_times": [
        {
          "discount": "-20%",
          "kind": "start_time",
          "label": "9:00 AM",
          "price_breakdown": [
            {
              "amount": "$169.22",
              "label": "2 Adults × $84.61"
            }
          ],
          "regular_price": "$303.90",
          "starts_at": "2027-09-15T09:00:00+02:00",
          "taxes_note": "All taxes and fees included",
          "total_price": 243.12
        }
      ],
      "title": "Colosseum, Palatine Hill and Roman Forum Tour in English"
    }
  ],
  "participants": [
    {
      "ages": "Age 25-99",
      "category": "Adult",
      "count": 2
    }
  ]
}
```

### Notes

- Data comes from GetYourGuide and is returned as the source publishes it.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/getyourguide/availability.json`](../../../catalog/models/getyourguide/availability.json) · Store page: https://www.sandbase.ai/model/getyourguide/availability
