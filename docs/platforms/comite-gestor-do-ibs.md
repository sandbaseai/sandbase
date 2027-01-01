# Comite Gestor do IBS API: 4 endpoints with pricing and code examples

Call 4 Comite Gestor do IBS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cgibs-gov-br/get-page`](../models/cgibs-gov-br/get-page.md) | Reading the full text of a CGIBS news release or institutional page returned by list_news. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cgibs-gov-br%2Fget-page#inspect) |
| [`cgibs-gov-br/list-news`](../models/cgibs-gov-br/list-news.md) | Monitoring Brazil IBS/CBS tax reform rollout timelines, deadlines, and official CGIBS updates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cgibs-gov-br%2Flist-news#inspect) |
| [`cgibs-gov-br/list-ordinances`](../models/cgibs-gov-br/list-ordinances.md) | Tracking CGIBS administrative ordinances, appointments, and governance decisions. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cgibs-gov-br%2Flist-ordinances#inspect) |
| [`cgibs-gov-br/list-regulations`](../models/cgibs-gov-br/list-regulations.md) | Retrieving official CGIBS resolutions regulating Brazil's Imposto sobre Bens e Servicos (IBS). | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cgibs-gov-br%2Flist-regulations#inspect) |

## Quick start

[Preview `cgibs-gov-br/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cgibs-gov-br%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cgibs-gov-br/get-page", "url": "https://www.cgibs.gov.br/mni"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
