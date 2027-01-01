# Recreation.gov API: 8 endpoints with pricing and code examples

Call 8 Recreation.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`recreation/campground`](../models/recreation/campground.md) | Details, rules and prices for a campground_id from `search`. | variable (reference: $0.01) |
| [`recreation/campground-availability`](../models/recreation/campground-availability.md) | Which nights and which sites are open at a campground in a given month; distinguish reserved from closed and not-yet-released. | variable (reference: $0.01) |
| [`recreation/campsite`](../models/recreation/campsite.md) | Full detail and open nights for one campsite_id from `campsites` or `campground_availability`. | variable (reference: $0.01) |
| [`recreation/campsites`](../models/recreation/campsites.md) | List the sites of a campground_id, optionally filtered to a stay; then `campsite` for one site's full detail. | variable (reference: $0.01) |
| [`recreation/permit-availability`](../models/recreation/permit-availability.md) | Remaining permit quota per entry point/zone and date for a permit_id from `search` (entity_type permit). | variable (reference: $0.01) |
| [`recreation/reviews`](../models/recreation/reviews.md) | Read what visitors said about a campground_id or campsite_id. | variable (reference: $0.01) |
| [`recreation/search`](../models/recreation/search.md) | Start here to find a campground_id / permit_id / rec area id by name or place; then call `campground`, `campsites`,… | variable (reference: $0.01) |
| [`recreation/suggest`](../models/recreation/suggest.md) | Resolve a partial or ambiguous name to an entity id or to coordinates before `search`. | variable (reference: $0.01) |

## Quick start

[Preview `recreation/campground` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=recreation%2Fcampground) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "recreation/campground", "campground_id": "232447"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
