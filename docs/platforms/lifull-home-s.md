# LIFULL HOME'S API: 4 endpoints with pricing and code examples

Call 4 LIFULL HOME'S endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`homes-co-jp/get-building`](../models/homes-co-jp/get-building.md) | After search_buildings, with the building_id (or the pasted /archive/b-{id}/ URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=homes-co-jp%2Fget-building#inspect) |
| [`homes-co-jp/get-rental`](../models/homes-co-jp/get-rental.md) | With a room_hash from get_building's listed_rooms or a pasted https://www.homes.co.jp/chintai/room/{hash}/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=homes-co-jp%2Fget-rental#inspect) |
| [`homes-co-jp/get-unit`](../models/homes-co-jp/get-unit.md) | After get_building, with a unit_id from its units[] (or the pasted /archive/b-{id}/u-{unit}/ URL), when you need one unit's own rent… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=homes-co-jp%2Fget-unit#inspect) |
| [`homes-co-jp/search-buildings`](../models/homes-co-jp/search-buildings.md) | Search buildings in Japan by address or name keyword. Get building identifiers, transit access, year built, layout types, and active… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=homes-co-jp%2Fsearch-buildings#inspect) |

## Quick start

[Preview `homes-co-jp/get-building` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=homes-co-jp%2Fget-building) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "homes-co-jp/get-building", "building_id": "48701552"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
