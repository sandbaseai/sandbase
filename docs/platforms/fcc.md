# FCC API: 10 endpoints with pricing and code examples

Call 10 FCC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fcc/consumer-guide`](../models/fcc/consumer-guide.md) | Get FCC consumer guide text, summaries, metadata tags, outbound links, and printable PDF URLs by submitting a page slug or guide URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fconsumer-guide#inspect) |
| [`fcc/ecfs-filing`](../models/fcc/ecfs-filing.md) | You have an `id_submission` from `ecfs_filings` or an ECFS URL and want the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fecfs-filing#inspect) |
| [`fcc/ecfs-filings`](../models/fcc/ecfs-filings.md) | Start here for anything filed in an FCC docket: comments, ex parte notices, orders. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fecfs-filings#inspect) |
| [`fcc/ecfs-proceeding`](../models/fcc/ecfs-proceeding.md) | You have a docket number and want its title, bureau, comment deadlines and how many filings it holds. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fecfs-proceeding#inspect) |
| [`fcc/ecfs-proceedings`](../models/fcc/ecfs-proceedings.md) | Find the docket number for a topic (`query`: `net neutrality`) or confirm a docket exists before `ecfs_filings` / `ecfs_proceeding`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fecfs-proceedings#inspect) |
| [`fcc/edocs-document`](../models/fcc/edocs-document.md) | You have a `/document/{slug}` URL or a slug from `edocs_search` and want the document's metadata and attachment links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fedocs-document#inspect) |
| [`fcc/edocs-search`](../models/fcc/edocs-search.md) | Find Commission orders, public notices and news releases about a docket or by number; follow `documents[].slug` into `edocs_document`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fedocs-search#inspect) |
| [`fcc/geo-lookup`](../models/fcc/geo-lookup.md) | Map a latitude/longitude to its census block FIPS, county and FCC licensing market areas. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fgeo-lookup#inspect) |
| [`fcc/open-data-datasets`](../models/fcc/open-data-datasets.md) | Find the 4x4 dataset id for a topic (`broadband`, `consumer complaints`) before `open_data_rows`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fopen-data-datasets#inspect) |
| [`fcc/open-data-rows`](../models/fcc/open-data-rows.md) | Pull records from an FCC dataset such as consumer complaints (`3xyp-aqkj`) filtered and ordered with SoQL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fcc%2Fopen-data-rows#inspect) |

## Quick start

[Preview `fcc/consumer-guide` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fcc%2Fconsumer-guide) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fcc/consumer-guide", "slug": "dial-211-essential-community-services"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
