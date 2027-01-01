# UK IPO API: 4 endpoints with pricing and code examples

Call 4 UK IPO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`trademarks-ipo-gov-uk/get-trade-mark`](../models/trademarks-ipo-gov-uk/get-trade-mark.md) | When you have a trade mark number (UK000..., UK009... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trademarks-ipo-gov-uk%2Fget-trade-mark#inspect) |
| [`trademarks-ipo-gov-uk/get-trade-mark-history`](../models/trademarks-ipo-gov-uk/get-trade-mark-history.md) | For assignment, ownership-change and status timelines of a known trade mark number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trademarks-ipo-gov-uk%2Fget-trade-mark-history#inspect) |
| [`trademarks-ipo-gov-uk/list-owner-marks`](../models/trademarks-ipo-gov-uk/list-owner-marks.md) | After search_owners returned a client_id, or from the owner link on a case detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trademarks-ipo-gov-uk%2Flist-owner-marks#inspect) |
| [`trademarks-ipo-gov-uk/search-owners`](../models/trademarks-ipo-gov-uk/search-owners.md) | Start here when you know a company or person name but not a trade mark number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trademarks-ipo-gov-uk%2Fsearch-owners#inspect) |

## Quick start

[Preview `trademarks-ipo-gov-uk/get-trade-mark` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=trademarks-ipo-gov-uk%2Fget-trade-mark) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trademarks-ipo-gov-uk/get-trade-mark", "number": "UK00003500001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
