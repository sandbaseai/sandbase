# National Park Service API: 6 endpoints with pricing and code examples

Call 6 National Park Service endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`national-park-service/alerts`](../models/national-park-service/alerts.md) | Current NPS alerts for a park or state: closures, cautions, danger notices and park information such as road, trail or campground closures… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=national-park-service%2Falerts#inspect) |
| [`national-park-service/campgrounds`](../models/national-park-service/campgrounds.md) | NPS campgrounds in a park or state: site counts (reservable and first-come), amenities, fees, reservation info and URL, accessibility,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=national-park-service%2Fcampgrounds#inspect) |
| [`national-park-service/events`](../models/national-park-service/events.md) | Scheduled NPS events in a park or state over a date range: ranger programs, tours, talks and festivals, with dates, times, fees,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=national-park-service%2Fevents#inspect) |
| [`national-park-service/search`](../models/national-park-service/search.md) | Find US National Park Service sites by park code, state or keyword: description, coordinates, activities, entrance fees and passes,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=national-park-service%2Fsearch#inspect) |
| [`national-park-service/things-to-do`](../models/national-park-service/things-to-do.md) | NPS things to do in a park or state, including hikes and trails: description, duration, season, time of day, fees, reservation and pet… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=national-park-service%2Fthings-to-do#inspect) |
| [`national-park-service/visitor-centers`](../models/national-park-service/visitor-centers.md) | NPS visitor centers in a park or state: hours, amenities, address, contacts, directions and coordinates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=national-park-service%2Fvisitor-centers#inspect) |

## Quick start

[Preview `national-park-service/alerts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=national-park-service%2Falerts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "national-park-service/alerts"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
