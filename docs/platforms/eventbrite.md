# Eventbrite API: 17 endpoints with pricing and code examples

Call 17 Eventbrite endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Eventbrite in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Eventbrite%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`eventbrite/city-events`](../models/eventbrite/city-events.md) | List public events in an Eventbrite city by location slug, with optional filtering by category and search keyword. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fcity-events#inspect) |
| [`eventbrite/city-featured-events`](../models/eventbrite/city-featured-events.md) | List featured events from specific city page sections on Eventbrite, including top, nearby, free, or nightlife listings. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fcity-featured-events#inspect) |
| [`eventbrite/city-venues`](../models/eventbrite/city-venues.md) | List venues hosting events in a specified city, including addresses, geographic coordinates, and associated event listings. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fcity-venues#inspect) |
| [`eventbrite/event-categories`](../models/eventbrite/event-categories.md) | List the predefined event categories used by Eventbrite, including their internal slugs, display names, and rankings. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fevent-categories#inspect) |
| [`eventbrite/event-detail`](../models/eventbrite/event-detail.md) | Look up full details for an individual Eventbrite event using its event ID or URL. Returns venue location, dates and times in UTC, ticket… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fevent-detail#inspect) |
| [`eventbrite/events-by-date`](../models/eventbrite/events-by-date.md) | List Eventbrite events happening within relative timeframes such as today, this weekend, or this month. Filter listings by location slug,… | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fevents-by-date#inspect) |
| [`eventbrite/free-events`](../models/eventbrite/free-events.md) | List free events on Eventbrite by location, category, and keyword. Returns event schedules, venue names, street addresses, and ticket links. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Ffree-events#inspect) |
| [`eventbrite/free-events-by-date`](../models/eventbrite/free-events-by-date.md) | List free Eventbrite events filtered by date range, location, category, or keyword. Returns venue addresses, geographic coordinates, start… | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Ffree-events-by-date#inspect) |
| [`eventbrite/nearby-cities`](../models/eventbrite/nearby-cities.md) | List neighboring cities with active Eventbrite events based on a specified city location slug. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fnearby-cities#inspect) |
| [`eventbrite/online-events`](../models/eventbrite/online-events.md) | List public virtual events on Eventbrite with options to filter by category and search keywords. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fonline-events#inspect) |
| [`eventbrite/organizer-collections`](../models/eventbrite/organizer-collections.md) | List public event collections curated by an Eventbrite organizer using their organizer ID or profile URL. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Forganizer-collections#inspect) |
| [`eventbrite/organizer-detail`](../models/eventbrite/organizer-detail.md) | Get profile information, audience metrics, and event counts for an Eventbrite organizer using their organizer ID or profile URL. | [$0.002876 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Forganizer-detail#inspect) |
| [`eventbrite/organizer-events`](../models/eventbrite/organizer-events.md) | List events hosted by an Eventbrite organizer using their profile ID or URL. | [$0.002459 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Forganizer-events#inspect) |
| [`eventbrite/popular-cities`](../models/eventbrite/popular-cities.md) | List featured Eventbrite cities along with their location slugs and rankings. Accepts an optional limit parameter to restrict the count of… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Fpopular-cities#inspect) |
| [`eventbrite/search`](../models/eventbrite/search.md) | Search Eventbrite events by keyword and location, with title, date, venue, price, organizer and event link. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=eventbrite%2Fsearch#inspect) |
| [`eventbrite/top-organizers`](../models/eventbrite/top-organizers.md) | List popular event organizers and their follower counts for a specified city. Provide a formatted city slug to retrieve ranked organizer… | [$0.023041 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Ftop-organizers#inspect) |
| [`eventbrite/trending-searches`](../models/eventbrite/trending-searches.md) | List popular search queries and ranking scores for a specific city on Eventbrite using a localized city slug. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=eventbrite%2Ftrending-searches#inspect) |

## Quick start

[Preview `eventbrite/city-events` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eventbrite%2Fcity-events) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/city-events", "city": "ny--new-york"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
