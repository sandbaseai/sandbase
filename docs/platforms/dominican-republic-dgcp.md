# Dominican Republic DGCP API: 6 endpoints with pricing and code examples

Call 6 Dominican Republic DGCP endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`datosabiertos-dgcp-gob-do/get-process`](../models/datosabiertos-dgcp-gob-do/get-process.md) | Use when you have a DGCP process_code and need full tender metadata, downloadable document links, and budgeted line items. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datosabiertos-dgcp-gob-do%2Fget-process#inspect) |
| [`datosabiertos-dgcp-gob-do/list-buying-units`](../models/datosabiertos-dgcp-gob-do/list-buying-units.md) | Use to resolve a buying_unit_code to its full institution name, acronym, address, and contact email, or to browse active purchasing units. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datosabiertos-dgcp-gob-do%2Flist-buying-units#inspect) |
| [`datosabiertos-dgcp-gob-do/search-contracts`](../models/datosabiertos-dgcp-gob-do/search-contracts.md) | Use to inspect awarded contract values, winners (RPE and legal name), payment terms, and portal links. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datosabiertos-dgcp-gob-do%2Fsearch-contracts#inspect) |
| [`datosabiertos-dgcp-gob-do/search-offers`](../models/datosabiertos-dgcp-gob-do/search-offers.md) | Use to see which suppliers bid on a tender, their quoted amounts, and bid evaluation status. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datosabiertos-dgcp-gob-do%2Fsearch-offers#inspect) |
| [`datosabiertos-dgcp-gob-do/search-processes`](../models/datosabiertos-dgcp-gob-do/search-processes.md) | Use to discover or filter Dominican public tenders (licitaciones, compras menores, contrataciones directas). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datosabiertos-dgcp-gob-do%2Fsearch-processes#inspect) |
| [`datosabiertos-dgcp-gob-do/search-suppliers`](../models/datosabiertos-dgcp-gob-do/search-suppliers.md) | Use to verify a vendor's RPE registration, legal form, MIPYME status, location, and contact details. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datosabiertos-dgcp-gob-do%2Fsearch-suppliers#inspect) |

## Quick start

[Preview `datosabiertos-dgcp-gob-do/get-process` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=datosabiertos-dgcp-gob-do%2Fget-process) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "datosabiertos-dgcp-gob-do/get-process", "process_code": "HMCG-DAF-CD-2026-0065"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
