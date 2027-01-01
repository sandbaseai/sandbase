# IronPlanet API: 5 endpoints with pricing and code examples

Call 5 IronPlanet endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ironplanet/get-equipment-preview`](../models/ironplanet/get-equipment-preview.md) | Fetch what the site exposes anonymously for an item found with `list_equipment` or `list_auction_lots`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ironplanet%2Fget-equipment-preview#inspect) |
| [`ironplanet/list-auction-lots`](../models/ironplanet/list-auction-lots.md) | List the lots of an auction found with `list_upcoming_auctions`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ironplanet%2Flist-auction-lots#inspect) |
| [`ironplanet/list-equipment`](../models/ironplanet/list-equipment.md) | Browse or filter equipment for sale by category or make; discover filter values via `include_facets`; paginate with `continuation`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ironplanet%2Flist-equipment#inspect) |
| [`ironplanet/list-upcoming-auctions`](../models/ironplanet/list-upcoming-auctions.md) | Find the sale group ids of upcoming online auctions before listing their lots. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ironplanet%2Flist-upcoming-auctions#inspect) |
| [`ironplanet/suggest`](../models/ironplanet/suggest.md) | Turn a free-text equipment keyword into the category slug / make filter that `list_equipment` needs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ironplanet%2Fsuggest#inspect) |

## Quick start

[Preview `ironplanet/get-equipment-preview` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ironplanet%2Fget-equipment-preview) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ironplanet/get-equipment-preview", "equip_id": "14994469"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
