# GolfNow US API: 8 endpoints with pricing and code examples

Call 8 GolfNow US endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`golfnow/course-detail`](../models/golfnow/course-detail.md) | Details for one `facility_id`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Fcourse-detail#inspect) |
| [`golfnow/course-reviews`](../models/golfnow/course-reviews.md) | Read what golfers wrote about a course. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Fcourse-reviews#inspect) |
| [`golfnow/courses-near`](../models/golfnow/courses-near.md) | Discover courses near a place (coordinates from `suggest_locations`); then call `facility_tee_times` with a `facility_id`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Fcourses-near#inspect) |
| [`golfnow/facility-day-summaries`](../models/golfnow/facility-day-summaries.md) | Pick a day before calling `facility_tee_times`; up to 31 days per call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Ffacility-day-summaries#inspect) |
| [`golfnow/facility-tee-times`](../models/golfnow/facility-tee-times.md) | Availability and displayed prices for a known `facility_id` on one day. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Ffacility-tee-times#inspect) |
| [`golfnow/search-courses`](../models/golfnow/search-courses.md) | Find a `facility_id` from a course name; every id-keyed function needs one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Fsearch-courses#inspect) |
| [`golfnow/suggest-locations`](../models/golfnow/suggest-locations.md) | Turn a place name into latitude/longitude for `courses_near`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Fsuggest-locations#inspect) |
| [`golfnow/tee-time-rates`](../models/golfnow/tee-time-rates.md) | Expand `has_more_rates` on a `facility_tee_times` row. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=golfnow%2Ftee-time-rates#inspect) |

## Quick start

[Preview `golfnow/course-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=golfnow%2Fcourse-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "golfnow/course-detail", "facility_id": 877}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
