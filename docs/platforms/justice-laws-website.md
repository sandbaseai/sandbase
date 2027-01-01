# Justice Laws Website API: 6 endpoints with pricing and code examples

Call 6 Justice Laws Website endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`laws-lois-justice-gc-ca/get-legislation`](../models/laws-lois-justice-gc-ca/get-legislation.md) | Get the structure and identifiers of a statute or regulation before reading sections, or find the regulations made under an act. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=laws-lois-justice-gc-ca%2Fget-legislation#inspect) |
| [`laws-lois-justice-gc-ca/get-page`](../models/laws-lois-justice-gc-ca/get-page.md) | Read a run of sections or a whole part in order (the table of contents in get_legislation gives each heading's page URL), or page through… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=laws-lois-justice-gc-ca%2Fget-page#inspect) |
| [`laws-lois-justice-gc-ca/get-provision`](../models/laws-lois-justice-gc-ca/get-provision.md) | Quote or check what a federal provision says ('Criminal Code s. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=laws-lois-justice-gc-ca%2Fget-provision#inspect) |
| [`laws-lois-justice-gc-ca/list-legislation`](../models/laws-lois-justice-gc-ca/list-legislation.md) | Find the code of an act or regulation by its title ('Criminal Code' is under C, kind acts) when you know the name but not the code; pass… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=laws-lois-justice-gc-ca%2Flist-legislation#inspect) |
| [`laws-lois-justice-gc-ca/list-versions`](../models/laws-lois-justice-gc-ca/list-versions.md) | Find which consolidation of a whole act or regulation applied on a date, or list its amendment history by version. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=laws-lois-justice-gc-ca%2Flist-versions#inspect) |
| [`laws-lois-justice-gc-ca/search-legislation`](../models/laws-lois-justice-gc-ca/search-legislation.md) | Find which federal act or regulation, and which section, deals with a topic ('privacy commissioner delegation', 'abatement of duties'). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=laws-lois-justice-gc-ca%2Fsearch-legislation#inspect) |

## Quick start

[Preview `laws-lois-justice-gc-ca/get-legislation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=laws-lois-justice-gc-ca%2Fget-legislation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "laws-lois-justice-gc-ca/get-legislation", "code": "A-1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
