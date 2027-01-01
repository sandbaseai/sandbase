# Agenzia delle Entrate API: 4 endpoints with pricing and code examples

Call 4 Agenzia delle Entrate endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`agenziaentrate-gov-it/get-page`](../models/agenziaentrate-gov-it/get-page.md) | When you have a specific agenziaentrate.gov.it portal article, press release, or guidance URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=agenziaentrate-gov-it%2Fget-page#inspect) |
| [`agenziaentrate-gov-it/list-news-rss`](../models/agenziaentrate-gov-it/list-news-rss.md) | To get the latest official press releases and portal announcements from Agenzia delle Entrate. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=agenziaentrate-gov-it%2Flist-news-rss#inspect) |
| [`agenziaentrate-gov-it/list-normativa-rss`](../models/agenziaentrate-gov-it/list-normativa-rss.md) | To get the latest official Italian tax guidance, rulings, and regulatory publications. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=agenziaentrate-gov-it%2Flist-normativa-rss#inspect) |
| [`agenziaentrate-gov-it/list-regulatory-docs`](../models/agenziaentrate-gov-it/list-regulatory-docs.md) | To find Italian tax circulars, provvedimenti, resolutions, interpello answers (risposte) or press releases, current or archived by year… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=agenziaentrate-gov-it%2Flist-regulatory-docs#inspect) |

## Quick start

[Preview `agenziaentrate-gov-it/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=agenziaentrate-gov-it%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agenziaentrate-gov-it/get-page", "url": "https://www.agenziaentrate.gov.it/portale/-/la-partita-iva-si-apre-online.-al-via-il-nuovo-servizio-per-chi-avvia-un-attivit%C3%A0-artistica-o-professionale"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
