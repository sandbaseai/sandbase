# Skyscanner Flight Search API: pricing, parameters and code examples

`skyscanner/flights` · data API · Skyscanner · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/skyscanner.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=skyscanner%2Fflights#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search flight itineraries, schedules, and ticket rates across travel agencies and airlines. Requires departure and arrival place identifiers along with an outbound travel date.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fflights#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fflights#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

These examples search one way, 14 days from today (UTC). For another departure, set `outbound_date` to a future `YYYY-MM-DD` date.

**curl**

```bash
outbound=$(date -ud '+14 days' +%F 2>/dev/null || date -u -v+14d +%F) &&
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skyscanner/flights", "departure_id": "95673577", "arrival_id": "95565041", "outbound_date": "'"$outbound"'"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from datetime import datetime, timedelta, timezone
from sandbase import SandBase

result = SandBase().run('skyscanner/flights', {'departure_id': '95673577', 'arrival_id': '95565041', 'outbound_date': (datetime.now(timezone.utc) + timedelta(days=14)).date().isoformat()})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("skyscanner/flights", {
  "departure_id": "95673577",
  "arrival_id": "95565041",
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
	result, err := c.Run(ctx, "skyscanner/flights", sandbase.Params{
		"departure_id": "95673577",
		"arrival_id": "95565041",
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

Same call via the path form: `POST /v1/api/skyscanner/flights` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Parameter defines the Skyscanner market (country) to use for the search (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Prices and booking options can differ by market.  |
| `hl` | string |  | Parameter defines the language of the results (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United States).  |
| `adults` | string |  | Parameter defines the number of adults, from 1 (default) to 8.  |
| `sort_by` | string |  | Parameter defines the sorting of the itineraries, like the tabs of Skyscanner's results. It defaults to best, Skyscanner's own ranking of price, duration, and stops. Available options: best - Best (default) cheapest -…  |
| `currency` | string |  | Parameter defines the currency of the returned prices (e.g., USD, EUR, or JPY). It defaults to the currency of the market (USD in the United States).  |
| `arrival_id` | string | yes | Parameter defines the arrival airport, city, or country, with its Skyscanner place ID (e.g., 95565041 for Paris Charles de Gaulle Airport, 27539733 for all Paris airports, or 29475369 for Spain). Find place IDs with…  |
| `return_date` | string |  | Parameter defines the return date of a round trip, up to 1 year ahead. The format is **YYYY-MM-DD** (e.g., 2027-02-02). Without it, the search is for one-way flights.  |
| `departure_id` | string | yes | Parameter defines the departure airport, city, or country, with its Skyscanner place ID (e.g., 95673577 for San Francisco International Airport, 27544008 for all London airports, or 29475260 for Poland). Find place IDs…  |
| `travel_class` | string |  | Parameter defines the travel class. Available options: 1 - Economy (default) 2 - Premium economy 3 - Business 4 - First  |
| `children_ages` | string |  | Parameter defines the age of each child at the time of travel, from 0 to 17. It's a comma-separated list of up to 8 ages (e.g., 8 for one child, or 8,1 for a child and an infant), with at most 1 infant (under 2) per…  |
| `outbound_date` | string | yes | Parameter defines the outbound date, up to 1 year ahead. The format is **YYYY-MM-DD** (e.g., 2027-01-26).  |

## Details

This endpoint retrieves flight search results from Skyscanner, including pricing comparisons, airline carriers, layovers, and travel durations. Queries require departure and arrival location IDs alongside travel dates, passenger counts, and travel classes. Responses also include booking redirect links and route-specific carbon emission statistics.

### Use cases

- Compare ticket rates across airlines and third-party travel agencies for a specific route.
- Monitor carbon emissions across different flight legs and itineraries.
- Retrieve detailed flight connection times and airport layovers for travel planning tools.
- Integrate multi-passenger fare lookups with custom cabin classes into flight aggregators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/skyscanner/flights" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"departure_id": "95673577", "arrival_id": "95565041", "outbound_date": "2027-02-10"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `departure_id` | string | Yes | Parameter defines the departure airport, city, or country, with its Skyscanner place ID (e.g., 95673577 for San Francisco International Airport, 27544008 for all London airports, or 29475260 for Poland). Find place IDs with the [Skyscanner Autocomplete API](https://serpapi.com/skyscanner-autocomplete-api). |
| `arrival_id` | string | Yes | Parameter defines the arrival airport, city, or country, with its Skyscanner place ID (e.g., 95565041 for Paris Charles de Gaulle Airport, 27539733 for all Paris airports, or 29475369 for Spain). Find place IDs with the [Skyscanner Autocomplete API](https://serpapi.com/skyscanner-autocomplete-api). |
| `gl` | string | No | Parameter defines the Skyscanner market (country) to use for the search (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Prices and booking options can differ by market. |
| `hl` | string | No | Parameter defines the language of the results (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United States). |
| `currency` | string | No | Parameter defines the currency of the returned prices (e.g., USD, EUR, or JPY). It defaults to the currency of the market (USD in the United States). |
| `outbound_date` | string | Yes | Parameter defines the outbound date, up to 1 year ahead. The format is **YYYY-MM-DD** (e.g., 2027-01-26). |
| `return_date` | string | No | Parameter defines the return date of a round trip, up to 1 year ahead. The format is **YYYY-MM-DD** (e.g., 2027-02-02). Without it, the search is for one-way flights. |
| `adults` | string | No | Parameter defines the number of adults, from 1 (default) to 8. |
| `children_ages` | string | No | Parameter defines the age of each child at the time of travel, from 0 to 17. It's a comma-separated list of up to 8 ages (e.g., 8 for one child, or 8,1 for a child and an infant), with at most 1 infant (under 2) per adult. |
| `travel_class` | string | No | Parameter defines the travel class. Available options: 1 - Economy (default) 2 - Premium economy 3 - Business 4 - First |
| `sort_by` | string | No | Parameter defines the sorting of the itineraries, like the tabs of Skyscanner's results. It defaults to best, Skyscanner's own ranking of price, duration, and stops. Available options: best - Best (default) cheapest - Cheapest fastest - Fastest |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "itineraries": [
    {
      "booking_options": [
        {
          "agent": "Cheap Flights Fares",
          "agent_id": "cfus",
          "link": "https://www.skyscanner.com/transport_deeplink/4.0/US/en-US/USD/cfus/1/16216.10413.2027-02-10/air/trava/flights?itinerary=flight|-32677|83|16216|2027-02-10T18...",
          "price": 570.26,
          "rating": 4.56,
          "reviews": 1851
        }
      ],
      "carbon_emissions": {
        "difference_percent": -8,
        "this_flight": 599589,
        "typical_for_this_route": 657343
      },
      "formatted_price": "$571",
      "legs": [
        {
          "airlines": [
            {
              "code": "AF",
              "logo": "https://logos.skyscnr.com/images/airlines/favicon/AF.png",
              "name": "Air France"
            }
          ],
          "arrival_airport": {
            "id": "CDG",
            "name": "Paris Charles de Gaulle",
            "time": "2027-02-11 13:50"
          },
          "days_offset": 1,
          "departure_airport": {
            "id": "SFO",
            "name": "San Francisco International",
            "time": "2027-02-10 18:05"
          },
          "duration": 645,
          "flights": [
            {
              "airline": "Air France",
              "airline_logo": "https://logos.skyscnr.com/images/airlines/favicon/AF.png",
              "arrival_airport": {
                "id": "CDG",
                "name": "Paris Charles de Gaulle",
                "time": "2027-02-11 13:50"
              },
              "departure_airport": {
                "id": "SFO",
                "name": "San Francisco International",
                "time": "2027-02-10 18:05"
              },
              "duration": 645,
              "flight_number": "AF 83"
            }
          ],
          "stops": 0
        }
      ],
      "price": 570.26,
      "score": 0.999,
      "tags": [
        "shortest"
      ],
      "total_duration": 645
    }
  ],
  "search_information": {
    "total_results": 299
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:39 UTC",
    "id": "6b315a3fb917c7d019d7d59f",
    "json_endpoint": "https://serpapi.com/searches/CpVyjQ2AWT0t6sNz7RYvfeSkyPRV0qqBQH06JMDzgS8/6b315a3fb917c7d019d7d59f.json",
    "markdown_endpoint": "https://serpapi.com/searches/CpVyjQ2AWT0t6sNz7RYvfeSkyPRV0qqBQH06JMDzgS8/6b315a3fb917c7d019d7d59f.md",
    "prettify_html_file": "https://serpapi.com/searches/CpVyjQ2AWT0t6sNz7RYvfeSkyPRV0qqBQH06JMDzgS8/6b315a3fb917c7d019d7d59f.prettify",
    "processed_at": "2026-12-27 18:34:39 UTC",
    "raw_html_file": "https://serpapi.com/searches/CpVyjQ2AWT0t6sNz7RYvfeSkyPRV0qqBQH06JMDzgS8/6b315a3fb917c7d019d7d59f.html",
    "skyscanner_flights_url": "https://www.skyscanner.com/transport/flights/sfo/cdg/270210/?adultsv2=1&cabinclass=economy&rtn=0",
    "status": "Success",
    "total_time_taken": 16.19
  },
  "search_parameters": {
    "adults": 1,
    "arrival_id": "95565041",
    "currency": "USD",
    "departure_id": "95673577",
    "engine": "skyscanner_flights",
    "gl": "us",
    "hl": "en-US",
    "outbound_date": "2027-02-10"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `itineraries[].price` | Base numerical fare amount for the itinerary. |
| `itineraries[].booking_options[].agent` | Name of the airline or online travel agency providing the fare offer. |
| `itineraries[].booking_options[].link` | Direct destination URL to book the selected itinerary option. |
| `itineraries[].carbon_emissions.difference_percent` | Percentage difference in carbon emissions relative to the typical route footprint. |
| `itineraries[].legs[].duration` | Total transit duration for this leg in minutes. |
| `itineraries[].legs[].flights[].flight_number` | Carrier flight identifier, combining airline code and flight number. |
| `itineraries[].legs[].layovers[].name` | Name of the airport where a connection occurs. |
| `search_information.total_results` | Total count of matching flight itineraries found for the search query. |

### Notes

- Dates must follow the YYYY-MM-DD format up to one year in advance.
- Location parameters require Skyscanner place IDs rather than standard IATA airport codes.
- Round-trip queries require the return_date parameter; omitting it executes a one-way search.
- Passenger inputs accommodate between 1 and 8 adults, with children listed as comma-separated ages.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/skyscanner/flights.json`](../../../catalog/models/skyscanner/flights.json) · Store page: https://www.sandbase.ai/model/skyscanner/flights
