# Government Contracts API: 20 endpoints with pricing and code examples

Call 20 Government Contracts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Government Contracts in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Government%20Contracts%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gov-contracts/au-contracts`](../models/gov-contracts/au-contracts.md) | List recently released Australian federal government contracts within a chosen date range of up to 31 days. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fau-contracts#inspect) |
| [`gov-contracts/cl-tender-detail`](../models/gov-contracts/cl-tender-detail.md) | Retrieve comprehensive metadata for a single Chilean public procurement tender using its tender identifier, OCID, or official link. | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fcl-tender-detail#inspect) |
| [`gov-contracts/cl-tenders`](../models/gov-contracts/cl-tenders.md) | List public tender identifiers and official reference URLs for Chilean government procurement by month and year. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fcl-tenders#inspect) |
| [`gov-contracts/eu-awards`](../models/gov-contracts/eu-awards.md) | Search EU and EEA public contract award notices by country, CPV classification, date range, or keyword. Returns winning vendors, buyer… | [$0.019188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Feu-awards#inspect) |
| [`gov-contracts/eu-tender-detail`](../models/gov-contracts/eu-tender-detail.md) | Look up details for an EU public procurement notice using its TED notice number or URL. Returns buyer details, tender stages, contract… | [$0.002876 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Feu-tender-detail#inspect) |
| [`gov-contracts/pl-tender-detail`](../models/gov-contracts/pl-tender-detail.md) | Look up full details for a Polish public procurement notice using its BZP number. | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fpl-tender-detail#inspect) |
| [`gov-contracts/pl-tenders`](../models/gov-contracts/pl-tenders.md) | Search public procurement notices from the Polish BZP bulletin by keyword, CPV code, buyer name, or publication date range. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fpl-tenders#inspect) |
| [`gov-contracts/ua-recent-tenders`](../models/gov-contracts/ua-recent-tenders.md) | List recently modified public procurement tenders from Ukraine with an optional row count limit. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fua-recent-tenders#inspect) |
| [`gov-contracts/ua-tender-detail`](../models/gov-contracts/ua-tender-detail.md) | Look up detailed procurement information for a single Ukrainian Prozorro tender by its 32-character internal identifier. Returns contract… | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fua-tender-detail#inspect) |
| [`gov-contracts/ua-tenders`](../models/gov-contracts/ua-tenders.md) | Search Ukrainian public tenders on Prozorro by keyword, buyer name, or notice ID. Returns procurement details including buyer… | [$0.028791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fua-tenders#inspect) |
| [`gov-contracts/uk-tenders`](../models/gov-contracts/uk-tenders.md) | Search UK public procurement notices from Contracts Finder by keyword, date range, or procurement stage. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fuk-tenders#inspect) |
| [`gov-contracts/us-agencies`](../models/gov-contracts/us-agencies.md) | List top-level United States federal agencies with their current fiscal year budget authority, obligations, and outlays. Filter by agency… | [$0.003 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-agencies#inspect) |
| [`gov-contracts/us-grant-detail`](../models/gov-contracts/us-grant-detail.md) | Get comprehensive details for a specific United States federal funding opportunity using its opportunity identifier or URL. | [$0.001437 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-grant-detail#inspect) |
| [`gov-contracts/us-grants`](../models/gov-contracts/us-grants.md) | Search federal funding opportunities from Grants.gov using keywords, agency codes, funding categories, and opportunity status filters. | [$0.019188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-grants#inspect) |
| [`gov-contracts/us-spending-by-agency`](../models/gov-contracts/us-spending-by-agency.md) | List federal award totals aggregated by awarding agency across optional date ranges, categories, and keyword filters. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-agency#inspect) |
| [`gov-contracts/us-spending-by-industry`](../models/gov-contracts/us-spending-by-industry.md) | List total United States federal contract spending aggregated by NAICS industry code. Filter results by award category, date range, or… | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-industry#inspect) |
| [`gov-contracts/us-spending-by-product`](../models/gov-contracts/us-spending-by-product.md) | List total federal contract spending aggregated and ranked by Product and Service Code for specified date ranges or keyword filters. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-product#inspect) |
| [`gov-contracts/us-spending-by-state`](../models/gov-contracts/us-spending-by-state.md) | Get federal award totals, population counts, and per-capita spending figures across US states and territories. | [$0.067188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-state#inspect) |
| [`gov-contracts/us-spending-trend`](../models/gov-contracts/us-spending-trend.md) | Get US federal spending totals aggregated by fiscal quarter, month, or fiscal year. Filter results by award category, date range, and… | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-trend#inspect) |
| [`gov-contracts/us-top-recipients`](../models/gov-contracts/us-top-recipients.md) | List companies and institutions ranked by total federal award amounts for a chosen date range and award category. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-top-recipients#inspect) |

## Quick start

[Preview `gov-contracts/au-contracts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gov-contracts%2Fau-contracts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/au-contracts"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
