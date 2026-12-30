# Naver Flights Search API: pricing, parameters and code examples

`naver/flights` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fflights#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search domestic and international flight itineraries from Naver Flights using departure codes, arrival codes, dates, and passenger counts.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fflights#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fflights#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

These examples search one way, 14 days from today (UTC). For another departure, set `outbound_date` to a future `YYYY-MM-DD` date.

**curl**

```bash
outbound=$(date -ud '+14 days' +%F 2>/dev/null || date -u -v+14d +%F) &&
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/flights", "departure_id": "ICN", "arrival_id": "NRT", "outbound_date": "'"$outbound"'", "type": "2"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from datetime import datetime, timedelta, timezone
from sandbase import SandBase

result = SandBase().run('naver/flights', {'departure_id': 'ICN', 'arrival_id': 'NRT', 'outbound_date': (datetime.now(timezone.utc) + timedelta(days=14)).date().isoformat(), 'type': '2'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/flights", {
  "departure_id": "ICN",
  "arrival_id": "NRT",
  "outbound_date": new Date(Date.now() + 14 * 86400000).toISOString().slice(0, 10),
  "type": "2"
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
	result, err := c.Run(ctx, "naver/flights", sandbase.Params{
		"departure_id": "ICN",
		"arrival_id": "NRT",
		"outbound_date": time.Now().UTC().AddDate(0, 0, 14).Format("2006-01-02"),
		"type": "2",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/flights` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | string |  | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Like Naver Flights, each page has up to 200 flights, popular_flights are only on…  |
| `type` | string |  | Parameter defines the type of the flights. Available options: 1 - Round trip (default) 2 - One way 3 - Multi-city **When this parameter is set to 3, use multi_city_json to set the flights.**  |
| `stops` | string |  | Parameter defines the number of stops of the flights. Available options: 0 - Any number of stops (default) 1 - Nonstop only 2 - 1 stop or fewer **Flights within South Korea are all nonstop.**  |
| `adults` | string |  | Parameter defines the number of adults: passengers aged 12 and older, or 13 and older on flights within South Korea. Default to 1. **adults and children can add up to 9 passengers.**  |
| `sort_by` | string |  | Parameter defines the order of the flights, with the codes of the Google Flights API. Available options: 2 - Price 3 - Departure time 5 - Duration **Like Naver Flights, the API sorts international flights by price (2),…  |
| `children` | string |  | Parameter defines the number of children: passengers aged 2 to 11, or 2 to 12 on flights within South Korea. Default to 0.  |
| `arrival_id` | string |  | Parameter defines the arrival airport or city. Its format is the same as departure_id's (e.g., NRT for Narita International Airport, or TYO for Tokyo: Narita and Haneda). Naver Flights lists flights within South Korea…  |
| `return_date` | string |  | Parameter defines the return date. The format is YYYY-MM-DD (e.g., 2027-01-31). **Parameter is required when type is 1 (Round trip).** **Parameter can't be used when type is 2 (One way) or 3 (Multi-city).**  |
| `departure_id` | string |  | Parameter defines the departure airport or city. It's a 3-letter IATA airport code (e.g., ICN for Incheon International Airport), or the code of a city for all its airports (e.g., SEL for Seoul: Incheon and Gimpo). A…  |
| `travel_class` | string |  | Parameter defines the travel class. Available options: 1 - Economy (default) 2 - Premium economy 3 - Business 4 - First **Flights within South Korea only have 1 (Economy: 일반석, 할인석, and 특가석 seats) and 3 (Business:…  |
| `outbound_date` | string |  | Parameter defines the outbound date. The format is YYYY-MM-DD (e.g., 2027-01-26). **Parameter is required when type is 1 (Round trip) or 2 (One way).** **Parameter can't be used when type is 3 (Multi-city). Use date…  |
| `session_token` | string |  | Parameter defines the token that keeps the same Naver Flights search between pages. Naver Flights searches again a few minutes after a search, so without it, the next pages can repeat or skip flights. It's returned in…  |
| `infants_on_lap` | string |  | Parameter defines the number of infants under 24 months. Infants fly on the lap of an adult, so there can't be more infants than adults. Default to 0.  |
| `multi_city_json` | string |  | Parameter defines the flights of a multi-city trip. It's a JSON array of 2 to 4 flights, each with: departure_id - Departure airport or city, in the format of…  |
| `include_airlines` | string |  | Parameter defines the airlines of the flights. It's a comma-separated list of 2-character IATA airline codes (e.g., KE,OZ for Korean Air and Asiana Airlines).  |

## Details

This API retrieves scheduled flight options, ticket costs, and carrier details from Naver Flights. Users provide origin and destination airport codes alongside outbound and optional return dates. The returned payload contains detailed flight segments, carrier labels, duration totals, and carbon emission metrics.

### Use cases

- Track fare fluctuations across international routes departing from South Korean hubs.
- Compare direct journey times between competing regional airlines.
- Identify flight alternatives with lower carbon emissions on specific travel days.
- Display airline schedules and equipment models for one-way or round-trip bookings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/flights" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"departure_id": "ICN", "arrival_id": "NRT", "outbound_date": "2027-02-10", "type": "2"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `departure_id` | string | No | Parameter defines the departure airport or city. It's a 3-letter IATA airport code (e.g., ICN for Incheon International Airport), or the code of a city for all its airports (e.g., SEL for Seoul: Incheon and Gimpo). A code that is a city and one of its airports is the city, like in the search box of Naver Flights (e.g., BKK for Bangkok: Suvarnabhumi and Don Mueang). Head to the [Naver Flights cities page](https://serpapi.com/naver-flights-cities) for the codes of the cities. **Parameter is required, unless type is 3 (Multi-city).** |
| `arrival_id` | string | No | Parameter defines the arrival airport or city. Its format is the same as departure_id's (e.g., NRT for Narita International Airport, or TYO for Tokyo: Narita and Haneda). Naver Flights lists flights within South Korea (e.g., GMP to CJU) differently: each flight in each seat class, and each way of a round trip apart, in flights and return_flights. **Parameter is required, unless type is 3 (Multi-city).** |
| `type` | string | No | Parameter defines the type of the flights. Available options: 1 - Round trip (default) 2 - One way 3 - Multi-city **When this parameter is set to 3, use multi_city_json to set the flights.** |
| `outbound_date` | string | No | Parameter defines the outbound date. The format is YYYY-MM-DD (e.g., 2027-01-26). **Parameter is required when type is 1 (Round trip) or 2 (One way).** **Parameter can't be used when type is 3 (Multi-city). Use date inside multi_city_json instead.** |
| `return_date` | string | No | Parameter defines the return date. The format is YYYY-MM-DD (e.g., 2027-01-31). **Parameter is required when type is 1 (Round trip).** **Parameter can't be used when type is 2 (One way) or 3 (Multi-city).** |
| `travel_class` | string | No | Parameter defines the travel class. Available options: 1 - Economy (default) 2 - Premium economy 3 - Business 4 - First **Flights within South Korea only have 1 (Economy: 일반석, 할인석, and 특가석 seats) and 3 (Business: 비즈니스석). Like Naver Flights, the API lists them in every seat class when this parameter isn't set.** |
| `multi_city_json` | string | No | Parameter defines the flights of a multi-city trip. It's a JSON array of 2 to 4 flights, each with: departure_id - Departure airport or city, in the format of [departure_id](https://serpapi.com/naver-flights-api#api-parameters-search-query-departure-id). arrival_id - Arrival airport or city, in the format of [arrival_id](https://serpapi.com/naver-flights-api#api-parameters-search-query-arrival-id). date - Date of the flight, in the format of [outbound_date](https://serpapi.com/naver-flights-api#api-parameters-advanced-naver-flights-parameters-outbound-date). Example: [{"departure_id":"ICN","arrival_id":"NRT","date":"2027-01-26"},{"departure_id":"NRT","arrival_id":"HKG","date":"2027-01-30"},{"departure_id":"HKG","arrival_id":"ICN","date":"2027-02-03"}] **Naver Flights only searches multi-city trips of international flights: each flight needs an airport outside South Korea.** |
| `adults` | string | No | Parameter defines the number of adults: passengers aged 12 and older, or 13 and older on flights within South Korea. Default to 1. **adults and children can add up to 9 passengers.** |
| `children` | string | No | Parameter defines the number of children: passengers aged 2 to 11, or 2 to 12 on flights within South Korea. Default to 0. |
| `infants_on_lap` | string | No | Parameter defines the number of infants under 24 months. Infants fly on the lap of an adult, so there can't be more infants than adults. Default to 0. |
| `sort_by` | string | No | Parameter defines the order of the flights, with the codes of the Google Flights API. Available options: 2 - Price 3 - Departure time 5 - Duration **Like Naver Flights, the API sorts international flights by price (2), and flights within South Korea by departure time (3), by default.** |
| `stops` | string | No | Parameter defines the number of stops of the flights. Available options: 0 - Any number of stops (default) 1 - Nonstop only 2 - 1 stop or fewer **Flights within South Korea are all nonstop.** |
| `include_airlines` | string | No | Parameter defines the airlines of the flights. It's a comma-separated list of 2-character IATA airline codes (e.g., KE,OZ for Korean Air and Asiana Airlines). |
| `page` | string | No | Value is used to get results on a specific page. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Like Naver Flights, each page has up to 200 flights, popular_flights are only on the first page, and serpapi_pagination.next is only present when there's a next page. |
| `session_token` | string | No | Parameter defines the token that keeps the same Naver Flights search between pages. Naver Flights searches again a few minutes after a search, so without it, the next pages can repeat or skip flights. It's returned in serpapi_pagination.session_token, and the links of serpapi_pagination already include it. **The token expires 10 to 15 minutes after the search it comes from, when Naver Flights drops that search. Expired tokens have no effect.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "flights": [
    {
      "badges": [
        "최저가"
      ],
      "carbon_emissions": {
        "difference_percent": -10
      },
      "fare_type": "성인/모든 결제수단",
      "journeys": [
        {
          "flights": [
            {
              "airline": "에어부산",
              "airline_logo": "https://techminds.pstatic.net/flight/vertical-static/flight/airlines/BX.png",
              "airplane": "321",
              "arrival_airport": {
                "id": "NRT",
                "name": "나리타국제공항",
                "time": "2027-02-10 18:10"
              },
              "departure_airport": {
                "id": "ICN",
                "name": "인천국제공항",
                "time": "2027-02-10 15:35"
              },
              "duration": 155,
              "flight_number": "BX 265"
            }
          ],
          "total_duration": 155
        }
      ],
      "price": 145499
    }
  ],
  "popular_flights": [
    {
      "badges": [
        "예약 많은"
      ],
      "carbon_emissions": {
        "difference_percent": 80
      },
      "fare_type": "성인/IBK기업은행카드",
      "journeys": [
        {
          "flights": [
            {
              "airline": "파라타항공",
              "airline_logo": "https://techminds.pstatic.net/flight/vertical-static/flight/airlines/WE.png",
              "airplane": "332",
              "arrival_airport": {
                "id": "NRT",
                "name": "나리타국제공항",
                "time": "2027-02-10 12:05"
              },
              "departure_airport": {
                "id": "ICN",
                "name": "인천국제공항",
                "time": "2027-02-10 09:50"
              },
              "duration": 135,
              "flight_number": "WE 501"
            }
          ],
          "total_duration": 135
        }
      ],
      "price": 200100
    }
  ],
  "search_metadata": {
    "created_at": "2026-12-27 18:34:10 UTC",
    "id": "6b315a2266900ef53681d382",
    "json_endpoint": "https://serpapi.com/searches/C6YoG3DqopzCxF420LF3TAizFP_5UOdngIzILrGGgSo/6b315a2266900ef53681d382.json",
    "markdown_endpoint": "https://serpapi.com/searches/C6YoG3DqopzCxF420LF3TAizFP_5UOdngIzILrGGgSo/6b315a2266900ef53681d382.md",
    "naver_flights_url": "https://flight.naver.com/flights/international/ICN:airport-NRT:airport-20270210?adult=1&isDirect=false&fareType=Y",
    "prettify_html_file": "https://serpapi.com/searches/C6YoG3DqopzCxF420LF3TAizFP_5UOdngIzILrGGgSo/6b315a2266900ef53681d382.prettify",
    "processed_at": "2026-12-27 18:34:10 UTC",
    "raw_html_file": "https://serpapi.com/searches/C6YoG3DqopzCxF420LF3TAizFP_5UOdngIzILrGGgSo/6b315a2266900ef53681d382.html",
    "status": "Success",
    "total_time_taken": 8.92
  },
  "search_parameters": {
    "arrival_id": "NRT",
    "departure_id": "ICN",
    "engine": "naver_flights",
    "outbound_date": "2027-02-10",
    "type": "2"
  },
  "serpapi_pagination": {
    "current": 1
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `flights[].price` | The total cost of the itinerary in South Korean Won. |
| `flights[].fare_type` | The passenger category and card eligibility conditions required for the displayed fare. |
| `flights[].badges[]` | Promotional or feature tags attached to the flight, such as lowest fare. |
| `flights[].carbon_emissions.difference_percent` | The percentage difference in carbon output relative to typical flights on the route. |
| `flights[].journeys[].total_duration` | The total travel duration of the journey segment in minutes. |
| `flights[].journeys[].flights[].airline` | The operating carrier name in Korean. |
| `flights[].journeys[].flights[].flight_number` | The official designation and flight code for the journey segment. |
| `flights[].journeys[].flights[].departure_airport.time` | The scheduled departure timestamp in YYYY-MM-DD HH:MM format. |
| `flights[].journeys[].flights[].arrival_airport.time` | The scheduled arrival timestamp in YYYY-MM-DD HH:MM format. |
| `popular_flights[].price` | The cost of flights categorized under popular or high-demand itineraries. |

### Notes

- Airport identifiers must be 3-letter IATA codes or designated city codes.
- Dates require the YYYY-MM-DD format, with return dates restricted to round-trip queries.
- The combined total of adult and child passengers cannot exceed 9 individuals.
- Multi-city queries require multi_city_json with between 2 and 4 flight legs containing at least one international airport.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/flights.json`](../../../catalog/models/naver/flights.json) · Store page: https://www.sandbase.ai/model/naver/flights
