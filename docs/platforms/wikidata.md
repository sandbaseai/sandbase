# Wikidata API: 7 endpoints with pricing and code examples

Call 7 Wikidata endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`wikidata/entity-summary`](../models/wikidata/entity-summary.md) | Score how established a set of entities is (how many statements, identifiers, Wikipedia sitelinks, how often the item is viewed) before… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Fentity-summary#inspect) |
| [`wikidata/find-by-external-id`](../models/wikidata/find-by-external-id.md) | Resolve a record from another catalog to its Wikidata item (`imdb` + `tt0111161` -> Q172241, `viaf` + `113230702` -> Q42), then call… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Ffind-by-external-id#inspect) |
| [`wikidata/fulltext-search`](../models/wikidata/fulltext-search.md) | Search Wikidata items using text keywords and statement operators. Get matching entity lists with text snippets, page IDs, and total hit… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Ffulltext-search#inspect) |
| [`wikidata/get-claims`](../models/wikidata/get-claims.md) | Read a statement group in detail after `get_entity` or `search_entities`: headquarters (P159), founders (P112), employees (P1128) with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Fget-claims#inspect) |
| [`wikidata/get-entity`](../models/wikidata/get-entity.md) | Entity facts for a company or brand: the Wikidata item, official website, identifiers (LEI, CIK, X/LinkedIn/Facebook handles, Crunchbase,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Fget-entity#inspect) |
| [`wikidata/search-entities`](../models/wikidata/search-entities.md) | Find the Wikidata id (Q-number) of a company, brand, person or concept from its name, or a property id (P-number) from its label (`type:… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Fsearch-entities#inspect) |
| [`wikidata/sparql`](../models/wikidata/sparql.md) | Graph questions no other function answers: all companies headquartered in a city, every item with a given identifier value, label lookups… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wikidata%2Fsparql#inspect) |

## Quick start

[Preview `wikidata/entity-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wikidata%2Fentity-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikidata/entity-summary", "ids": ["Q312", "Q95"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
