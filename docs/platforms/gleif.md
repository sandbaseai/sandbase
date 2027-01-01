# GLEIF API: 11 endpoints with pricing and code examples

Call 11 GLEIF endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gleif/by-registration`](../models/gleif/by-registration.md) | Use when you hold a company's local register number instead of its name, for example 17085815 (KvK) or 06159250015 (codice fiscale). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fby-registration#inspect) |
| [`gleif/direct-children`](../models/gleif/direct-children.md) | Page through reported direct accounting-consolidated children for an LEI. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fdirect-children#inspect) |
| [`gleif/direct-parent`](../models/gleif/direct-parent.md) | Retrieve the reported direct accounting-consolidating parent, or its reporting-exception record and reason. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fdirect-parent#inspect) |
| [`gleif/entity`](../models/gleif/entity.md) | Resolve an exact 20-character LEI to source identity, registration, mapped identifiers and relationship links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fentity#inspect) |
| [`gleif/records-changes`](../models/gleif/records-changes.md) | Rows of one Golden Copy delta file (IntraDay, LastDay, LastWeek or LastMonth) for lei2, rr or repex, streamed from the CSV zip by byte… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Frecords-changes#inspect) |
| [`gleif/records-get`](../models/gleif/records-get.md) | One LEI from api.gleif.org mapped onto Golden Copy CDF field names (LEI, Entity.LegalName, Entity.LegalJurisdiction,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Frecords-get#inspect) |
| [`gleif/records-list`](../models/gleif/records-list.md) | The full current Level 2 (rr, 'who owns whom') relationship list from the Golden Copy rr CSV zip, paginated with a cursor pinned to one… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Frecords-list#inspect) |
| [`gleif/search`](../models/gleif/search.md) | Search global registered entities by name: current legal name, previous legal and other names, and ASCII-transliterated names, with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fsearch#inspect) |
| [`gleif/source-status`](../models/gleif/source-status.md) | Cheap version check of the GLEIF Golden Copy: the latest publication (publication_id, published_at), and for lei2 (Level 1), rr (Level 2)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fsource-status#inspect) |
| [`gleif/ultimate-children`](../models/gleif/ultimate-children.md) | Page through reported ultimate accounting-consolidated children for an LEI. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fultimate-children#inspect) |
| [`gleif/ultimate-parent`](../models/gleif/ultimate-parent.md) | Retrieve the reported ultimate accounting-consolidating parent, or its reporting-exception record and reason. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gleif%2Fultimate-parent#inspect) |

## Quick start

[Preview `gleif/by-registration` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gleif%2Fby-registration) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gleif/by-registration", "registered_as": "17085815"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
