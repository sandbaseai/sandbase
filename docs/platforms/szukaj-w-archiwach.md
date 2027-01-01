# Szukaj w Archiwach API: 6 endpoints with pricing and code examples

Call 6 Szukaj w Archiwach endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`szukajwarchiwach-gov-pl/find-by-reference`](../models/szukajwarchiwach-gov-pl/find-by-reference.md) | Turning a citation such as 39/1/0/4/18512 or 11/739/0 into the unit_id or fonds_id that unit, fonds and list_units take. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=szukajwarchiwach-gov-pl%2Ffind-by-reference#inspect) |
| [`szukajwarchiwach-gov-pl/fonds`](../models/szukajwarchiwach-gov-pl/fonds.md) | Understanding a collection before going through it, and getting its series ids. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=szukajwarchiwach-gov-pl%2Ffonds#inspect) |
| [`szukajwarchiwach-gov-pl/list-units`](../models/szukajwarchiwach-gov-pl/list-units.md) | Going through a fonds: every register of a parish, or the files of an office for given years. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=szukajwarchiwach-gov-pl%2Flist-units#inspect) |
| [`szukajwarchiwach-gov-pl/search`](../models/szukajwarchiwach-gov-pl/search.md) | Finding records by a person, place or subject: wills, notarial deeds, probate and court files, maps, photographs. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=szukajwarchiwach-gov-pl%2Fsearch#inspect) |
| [`szukajwarchiwach-gov-pl/search-civil-registers`](../models/szukajwarchiwach-gov-pl/search-civil-registers.md) | Finding where the birth, marriage and death records of a town or parish are kept and whether they are scanned. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=szukajwarchiwach-gov-pl%2Fsearch-civil-registers#inspect) |
| [`szukajwarchiwach-gov-pl/unit`](../models/szukajwarchiwach-gov-pl/unit.md) | Getting the scan list and image links of a file or register, or its full metadata. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=szukajwarchiwach-gov-pl%2Funit#inspect) |

## Quick start

[Preview `szukajwarchiwach-gov-pl/find-by-reference` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=szukajwarchiwach-gov-pl%2Ffind-by-reference) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "szukajwarchiwach-gov-pl/find-by-reference", "reference": "39/1/0/4/18512"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
