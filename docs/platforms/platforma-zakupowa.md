# Platforma Zakupowa API: 7 endpoints with pricing and code examples

Call 7 Platforma Zakupowa endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`platformazakupowa-pl/get-organization`](../models/platformazakupowa-pl/get-organization.md) | Resolve a REGON seen in list_organizations or a tender issuer to the buyer's registry details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Fget-organization#inspect) |
| [`platformazakupowa-pl/get-proceeding`](../models/platformazakupowa-pl/get-proceeding.md) | The authoritative live record of a proceeding found via search_proceedings, list_buyer_proceedings or a search_tenders result with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Fget-proceeding#inspect) |
| [`platformazakupowa-pl/get-tender`](../models/platformazakupowa-pl/get-tender.md) | Full record for an `id` returned by search_tenders; for platformazakupowa.pl tenders, `proceeding_id` links to get_proceeding for the live… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Fget-tender#inspect) |
| [`platformazakupowa-pl/list-buyer-proceedings`](../models/platformazakupowa-pl/list-buyer-proceedings.md) | List what one contracting authority is buying or has bought; slugs come from get_proceeding.buyer.slug or search_tenders.buyer_slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Flist-buyer-proceedings#inspect) |
| [`platformazakupowa-pl/list-organizations`](../models/platformazakupowa-pl/list-organizations.md) | Enumerate buyers; follow `regon` into get_organization. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Flist-organizations#inspect) |
| [`platformazakupowa-pl/search-proceedings`](../models/platformazakupowa-pl/search-proceedings.md) | Browse or keyword-search proceedings that are currently open on platformazakupowa.pl itself (freshest state); ended proceedings are only… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Fsearch-proceedings#inspect) |
| [`platformazakupowa-pl/search-tenders`](../models/platformazakupowa-pl/search-tenders.md) | Find tenders by keyword or filters; follow `id` into get_tender and, for provider `pz`, `proceeding_id` into get_proceeding. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platformazakupowa-pl%2Fsearch-tenders#inspect) |

## Quick start

[Preview `platformazakupowa-pl/get-organization` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=platformazakupowa-pl%2Fget-organization) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "platformazakupowa-pl/get-organization", "regon": "670110416"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
