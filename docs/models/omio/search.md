# Omio Trip Search API: pricing, parameters and code examples

`omio/search` · data API · Omio · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/omio.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=omio%2Fsearch#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search multi-modal transit options across trains, buses, and flights using departure and arrival place identifiers and travel dates.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=omio%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=omio%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

These examples search one way, 14 days from today (UTC). For another departure, set `outbound_date` to a future `YYYY-MM-DD` date.

**curl**

```bash
outbound=$(date -ud '+14 days' +%F 2>/dev/null || date -u -v+14d +%F) &&
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "omio/search", "departure_id": "376217", "arrival_id": "376946", "outbound_date": "'"$outbound"'"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from datetime import datetime, timedelta, timezone
from sandbase import SandBase

result = SandBase().run('omio/search', {'departure_id': '376217', 'arrival_id': '376946', 'outbound_date': (datetime.now(timezone.utc) + timedelta(days=14)).date().isoformat()})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("omio/search", {
  "departure_id": "376217",
  "arrival_id": "376946",
  "outbound_date": new Date(Date.now() + 14 * 86400000).toISOString().slice(0, 10)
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
	result, err := c.Run(ctx, "omio/search", sandbase.Params{
		"departure_id": "376217",
		"arrival_id": "376946",
		"outbound_date": time.Now().UTC().AddDate(0, 0, 14).Format("2006-01-02"),
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/omio/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `hl` | string |  | Parameter defines the language of the results, like the language selected on Omio (e.g., en for English (US), en-gb for English (UK), or de for German). It defaults to en. Head to the [Omio languages…  |
| `adults` | string |  | Parameter defines the number of adults (ages 26 to 57). It defaults to 1 when youth_ages and senior_ages aren't set, and to 0 otherwise. **There can be up to 9 passengers in total.**  |
| `currency` | string |  | Parameter defines the currency of the returned prices. It defaults to the currency Omio uses for the language (e.g., USD for en, GBP for en-gb, or EUR for de). Head to the [Omio currencies…  |
| `arrival_id` | string | yes | Parameter defines the arrival place. It's an Omio place ID of a city, a station, an airport, or a port (e.g., 376946 for Munich, or 329668 for Munich Hbf). It must be different from departure_id.  |
| `youth_ages` | string |  | Parameter defines the ages of youths (ages 0 to 25). It's a comma-separated list with one age per youth (e.g., 8,17 for two youths aged 8 and 17).  |
| `return_date` | string |  | Parameter defines the return date, for a round trip. The format is **YYYY-MM-DD** (e.g., 2027-01-05). It can't be earlier than outbound_date. **Round trip results are the outbound journeys, with the outbound price. Use…  |
| `return_time` | string |  | Parameter defines the time Omio searches return trains from, like "Depart at" on Omio. The format is **HH:MM** (e.g., 16:00). On routes where Omio searches trains in a time window, the window starts at this time…  |
| `senior_ages` | string |  | Parameter defines the ages of seniors (ages 58 and above). It's a comma-separated list with one age per senior (e.g., 65).  |
| `departure_id` | string | yes | Parameter defines the departure place. It's an Omio place ID of a city, a station, an airport, or a port (e.g., 376217 for Berlin, or 334196 for Berlin Hbf). A city includes all its stations, airports, and ports. The…  |
| `outbound_date` | string | yes | Parameter defines the outbound date. The format is **YYYY-MM-DD** (e.g., 2027-01-02).  |
| `outbound_time` | string |  | Parameter defines the time Omio searches outbound trains from, like "Depart at" on Omio. The format is **HH:MM** (e.g., 14:00). On routes where Omio searches trains in a time window, the window starts at this time…  |
| `departure_token` | string |  | Parameter is used to select an outbound journey and get its return journeys. Find this token in the round trip results. It must be used with the same parameters as the search the token comes from, including…  |

## Details

Retrieve journey schedules, carriers, durations, and booking links across various transportation modes. Requests require Omio place identifiers for departure and arrival locations alongside an outbound travel date. Optional settings support round trips, specific passenger age groups, and preferred departure time windows.

### Use cases

- Compare transit times and itineraries between bus and flight options for specific city pairs.
- Retrieve transfer details and layover durations for ground transport routes across Europe.
- Display multi-carrier travel schedules and direct reservation links inside travel planning dashboards.
- Monitor itinerary durations and scheduled transfer stops for regional intercity travel.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/omio/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"departure_id": "376217", "arrival_id": "376946", "outbound_date": "2027-02-10"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `departure_id` | string | Yes | Parameter defines the departure place. It's an Omio place ID of a city, a station, an airport, or a port (e.g., 376217 for Berlin, or 334196 for Berlin Hbf). A city includes all its stations, airports, and ports. The id of every station in the results is a place ID. Omio's route pages also have them in the departure_fk and arrival_fk fields of their search form (e.g., [Berlin to Munich](https://www.omio.com/trains/berlin/munich)). |
| `arrival_id` | string | Yes | Parameter defines the arrival place. It's an Omio place ID of a city, a station, an airport, or a port (e.g., 376946 for Munich, or 329668 for Munich Hbf). It must be different from departure_id. |
| `hl` | string | No | Parameter defines the language of the results, like the language selected on Omio (e.g., en for English (US), en-gb for English (UK), or de for German). It defaults to en. Head to the [Omio languages page](https://serpapi.com/omio-languages) for a full list of supported languages. |
| `currency` | string | No | Parameter defines the currency of the returned prices. It defaults to the currency Omio uses for the language (e.g., USD for en, GBP for en-gb, or EUR for de). Head to the [Omio currencies page](https://serpapi.com/omio-currencies) for a full list of supported currency codes. |
| `outbound_date` | string | Yes | Parameter defines the outbound date. The format is **YYYY-MM-DD** (e.g., 2027-01-02). |
| `return_date` | string | No | Parameter defines the return date, for a round trip. The format is **YYYY-MM-DD** (e.g., 2027-01-05). It can't be earlier than outbound_date. **Round trip results are the outbound journeys, with the outbound price. Use the departure_token of a journey to get its return journeys.** |
| `outbound_time` | string | No | Parameter defines the time Omio searches outbound trains from, like "Depart at" on Omio. The format is **HH:MM** (e.g., 14:00). On routes where Omio searches trains in a time window, the window starts at this time (usually 08:00 without it). The results have every train Omio returns, including trains that depart outside the window. Other routes have all the trains of the day, whatever this time. It doesn't apply to buses, flights, or ferries. |
| `return_time` | string | No | Parameter defines the time Omio searches return trains from, like "Depart at" on Omio. The format is **HH:MM** (e.g., 16:00). On routes where Omio searches trains in a time window, the window starts at this time (usually 12:00 without it). The results have every train Omio returns, including trains that depart outside the window. Other routes have all the trains of the day, whatever this time. It can only be used with return_date. |
| `adults` | string | No | Parameter defines the number of adults (ages 26 to 57). It defaults to 1 when youth_ages and senior_ages aren't set, and to 0 otherwise. **There can be up to 9 passengers in total.** |
| `youth_ages` | string | No | Parameter defines the ages of youths (ages 0 to 25). It's a comma-separated list with one age per youth (e.g., 8,17 for two youths aged 8 and 17). |
| `senior_ages` | string | No | Parameter defines the ages of seniors (ages 58 and above). It's a comma-separated list with one age per senior (e.g., 65). |
| `departure_token` | string | No | Parameter is used to select an outbound journey and get its return journeys. Find this token in the round trip results. It must be used with the same parameters as the search the token comes from, including return_date. Head to the [Omio Round Trips API](https://serpapi.com/omio-round-trips) page for more details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buses": [
    {
      "arrival_station": {
        "id": "16811044",
        "name": "München, Fröttmaning P+R Parkplatz",
        "time": "2027-02-10 17:35"
      },
      "booking_link": "https://www.omio.com/app/search-frontend/journey/bus/-1630753394/ED9BDC94CB16B4826908B85765B7A8544/2936341726823962863?locale=en&origin_domain=com",
      "company": "FlixBus",
      "company_logo": "https://static.omio.design/web/logos/63/meinfernbus_flixbus.png",
      "departure_station": {
        "id": "16906345",
        "name": "Berlin, Zentraler Omnibusbahnhof (ZOB)",
        "time": "2027-02-10 07:00"
      },
      "layovers": [
        {
          "duration": 70,
          "id": "3346249",
          "name": "Praha, ÚAN Florenc"
        }
      ],
      "price": 47.38,
      "segments": [
        {
          "arrival_station": {
            "id": "3346249",
            "name": "Praha, ÚAN Florenc",
            "time": "2027-02-10 11:40"
          },
          "company": "FlixBus",
          "company_logo": "https://static.omio.design/web/logos/63/meinfernbus_flixbus.png",
          "departure_station": {
            "id": "16906345",
            "name": "Berlin, Zentraler Omnibusbahnhof (ZOB)",
            "time": "2027-02-10 07:00"
          },
          "duration": 280,
          "transport_id": "FlixBus",
          "travel_mode": "bus"
        }
      ],
      "total_duration": 635
    }
  ],
  "flights": [
    {
      "arrival_station": {
        "iata_code": "MUC",
        "id": "313870",
        "name": "Munich Airport",
        "time": "2027-02-10 11:05"
      },
      "booking_link": "https://www.omio.com/app/search-frontend/journey/flight/-1755217715/ED9BDC94CB16B4826908B85765B7A8544/5682424172165866949?locale=en&origin_domain=com",
      "company": "Lufthansa",
      "company_logo": "https://static.omio.design/web/logos/63/lufthansa.png",
      "departure_station": {
        "iata_code": "BER",
        "id": "17134736",
        "name": "Berlin Brandenburg Airport",
        "time": "2027-02-10 09:55"
      },
      "price": 129.6,
      "segments": [
        {
          "arrival_station": {
            "iata_code": "MUC",
            "id": "313870",
            "name": "Munich Airport",
            "time": "2027-02-10 11:05"
          },
          "company": "Lufthansa",
          "company_logo": "https://static.omio.design/web/logos/63/lufthansa.png",
          "departure_station": {
            "iata_code": "BER",
            "id": "17134736",
            "name": "Berlin Brandenburg Airport",
            "time": "2027-02-10 09:55"
          },
          "duration": 70,
          "transport_id": "LH1949",
          "travel_mode": "flight"
        }
      ],
      "total_duration": 70
    }
  ],
  "search_metadata": {
    "created_at": "2026-12-27 18:34:19 UTC",
    "id": "6b315a2b6f082b5c1fa759eb",
    "json_endpoint": "https://serpapi.com/searches/34Q3WFs0LyCAHn_mb5wCH2akzISRZbJG0_LtEi5ZTks/6b315a2b6f082b5c1fa759eb.json",
    "markdown_endpoint": "https://serpapi.com/searches/34Q3WFs0LyCAHn_mb5wCH2akzISRZbJG0_LtEi5ZTks/6b315a2b6f082b5c1fa759eb.md",
    "omio_url": "https://www.omio.com/app/search-frontend/results/ED9BDC94CB16B4826908B85765B7A8544/train?locale=en&origin_domain=com",
    "prettify_html_file": "https://serpapi.com/searches/34Q3WFs0LyCAHn_mb5wCH2akzISRZbJG0_LtEi5ZTks/6b315a2b6f082b5c1fa759eb.prettify",
    "processed_at": "2026-12-27 18:34:19 UTC",
    "raw_html_file": "https://serpapi.com/searches/34Q3WFs0LyCAHn_mb5wCH2akzISRZbJG0_LtEi5ZTks/6b315a2b6f082b5c1fa759eb.html",
    "status": "Success",
    "total_time_taken": 5.02
  },
  "search_parameters": {
    "arrival_id": "376946",
    "currency": "USD",
    "departure_id": "376217",
    "engine": "omio",
    "hl": "en",
    "outbound_date": "2027-02-10"
  },
  "trains": [
    {
      "arrival_station": {
        "id": "329668",
        "name": "Munich Hbf",
        "time": "2027-02-10 12:41"
      },
      "booking_link": "https://www.omio.com/app/search-frontend/journey/train/1935260394/ED9BDC94CB16B4826908B85765B7A8544/4430863534441341985?locale=en&origin_domain=com",
      "company": "Deutsche Bahn",
      "company_logo": "https://static.omio.design/web/logos/63/deutsche_bahn.png",
      "departure_station": {
        "id": "334196",
        "name": "Berlin Hbf",
        "time": "2027-02-10 08:35"
      },
      "price": 62.23,
      "segments": [
        {
          "arrival_station": {
            "id": "329668",
            "name": "Munich Hbf",
            "time": "2027-02-10 12:41"
          },
          "company": "Deutsche Bahn",
          "company_logo": "https://static.omio.design/web/logos/63/deutsche_bahn.png",
          "departure_station": {
            "id": "334196",
            "name": "Berlin Hbf",
            "time": "2027-02-10 08:35"
          },
          "duration": 246,
          "transport_id": "ICE 1005",
          "travel_mode": "train"
        }
      ],
      "total_duration": 246
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `buses[].company` | Name of the transportation company operating the bus journey. |
| `buses[].departure_station.name` | Name of the departure station or bus terminal. |
| `buses[].arrival_station.time` | Scheduled arrival timestamp at the destination. |
| `buses[].price` | Ticket fare for the selected journey. |
| `buses[].total_duration` | Total duration of the journey in minutes. |
| `buses[].segments[].travel_mode` | Transportation mode utilized for a specific segment of the journey. |
| `flights[].departure_station.iata_code` | Three-letter IATA code identifying the departure airport. |
| `buses[].booking_link` | Direct URL to the reservation interface on Omio. |

### Notes

- Dates must use the YYYY-MM-DD format, and optional time filters must use HH:MM format.
- Requests support up to 9 total passengers across adults, youths, and seniors.
- For round trips, use the departure token from an outbound journey to retrieve matching return options.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/omio/search.json`](../../../catalog/models/omio/search.json) · Store page: https://www.sandbase.ai/model/omio/search
