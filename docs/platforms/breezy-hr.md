# Breezy HR API: 3 endpoints with pricing and code examples

Call 3 Breezy HR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`breezy/get-board`](../models/breezy/get-board.md) | To verify a slug, read the employer's profile, or learn the department and location values to filter list_positions with. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=breezy%2Fget-board#inspect) |
| [`breezy/get-position`](../models/breezy/get-position.md) | When you have a position id or friendly_id from list_positions or get_board, or a pasted https://<slug>.breezy.hr/p/<friendly_id> URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=breezy%2Fget-position#inspect) |
| [`breezy/list-positions`](../models/breezy/list-positions.md) | Start here with the employer's Breezy slug (the <slug> in https://<slug>.breezy.hr) or a pasted board URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=breezy%2Flist-positions#inspect) |

## Quick start

[Preview `breezy/get-board` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=breezy%2Fget-board) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "breezy/get-board", "slug": "carlson-home-photography"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
