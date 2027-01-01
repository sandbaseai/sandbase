# Fresha API: 4 endpoints with pricing and code examples

Call 4 Fresha endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fresha/professionals-professional-detail`](../models/fresha/professionals-professional-detail.md) | Detail read after search_professionals or autocomplete, or for a pasted fresha.com/p/ link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fresha%2Fprofessionals-professional-detail#inspect) |
| [`fresha/professionals-search-professionals`](../models/fresha/professionals-search-professionals.md) | Find a stylist, therapist or barber near a place; then pass the slug to professional_detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fresha%2Fprofessionals-search-professionals#inspect) |
| [`fresha/venues-autocomplete`](../models/fresha/venues-autocomplete.md) | Resolve a treatment name to a taxonomy id before search_venues, or find a venue/professional slug by name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fresha%2Fvenues-autocomplete#inspect) |
| [`fresha/venues-search-venues`](../models/fresha/venues-search-venues.md) | Discovery: find venues offering a treatment near a place, or check which venues have openings on a date; then pass a venue slug to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fresha%2Fvenues-search-venues#inspect) |

## Quick start

[Preview `fresha/professionals-professional-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fresha%2Fprofessionals-professional-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fresha/professionals-professional-detail", "slug": "hannamari-schwartz-6531344"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
