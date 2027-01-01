# legislation.gov.uk API: 3 endpoints with pricing and code examples

Call 3 legislation.gov.uk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`legislation-gov-uk/get-contents`](../models/legislation-gov-uk/get-contents.md) | Get the table of contents and metadata for a UK statute by type, year, and number. Retrieve an ordered hierarchy of parts, sections, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legislation-gov-uk%2Fget-contents#inspect) |
| [`legislation-gov-uk/lookup-identifier`](../models/legislation-gov-uk/lookup-identifier.md) | When you have an exact or near-exact title and need the `type`/`year`/`number` key; use `search_legislation` for word searches and paging. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legislation-gov-uk%2Flookup-identifier#inspect) |
| [`legislation-gov-uk/search-legislation`](../models/legislation-gov-uk/search-legislation.md) | Start here to find the `type`/`year`/`number` of an Act or instrument by title or subject words before calling `get_contents`,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=legislation-gov-uk%2Fsearch-legislation#inspect) |

## Quick start

[Preview `legislation-gov-uk/get-contents` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=legislation-gov-uk%2Fget-contents) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "legislation-gov-uk/get-contents", "number": 29, "type": "ukpga", "year": 2008}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
