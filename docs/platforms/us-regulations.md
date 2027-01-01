# US Regulations API: 12 endpoints with pricing and code examples

Call 12 US Regulations endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`us-regulations/agencies`](../models/us-regulations/agencies.md) | List and search federal agencies cataloged in the Federal Register by keyword. Results include agency names, abbreviations, descriptions,… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fagencies#inspect) |
| [`us-regulations/agency-stats`](../models/us-regulations/agency-stats.md) | List document counts and rankings for federal agencies with optional keyword and date filters. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fagency-stats#inspect) |
| [`us-regulations/cfr-part`](../models/us-regulations/cfr-part.md) | Get ordered regulatory section text within a specified Code of Federal Regulations title and part. | [$0.031667 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fcfr-part#inspect) |
| [`us-regulations/cfr-section`](../models/us-regulations/cfr-section.md) | Get the text and heading of a specific Code of Federal Regulations section using its title number and section identifier. | [$0.002876 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fcfr-section#inspect) |
| [`us-regulations/document-detail`](../models/us-regulations/document-detail.md) | Look up metadata, regulatory citations, and full-text links for a single Federal Register filing using its document number. | [$0.001667 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fdocument-detail#inspect) |
| [`us-regulations/open-comments`](../models/us-regulations/open-comments.md) | List federal regulatory documents whose public comment periods remain open, with optional filtering by agency slug or search keyword. | [$0.033584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fopen-comments#inspect) |
| [`us-regulations/presidential-documents`](../models/us-regulations/presidential-documents.md) | List presidential executive orders, proclamations, determinations, and memoranda with optional filters for president, date range, subtype,… | [$0.033584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fpresidential-documents#inspect) |
| [`us-regulations/public-inspection`](../models/us-regulations/public-inspection.md) | List documents filed for public inspection ahead of printing in the Federal Register, with optional filters for agency, document type, and… | [$0.033584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fpublic-inspection#inspect) |
| [`us-regulations/publication-trend`](../models/us-regulations/publication-trend.md) | Get counts of Federal Register documents grouped by day or month across a specified date range. Filter results by specific keywords to… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fpublication-trend#inspect) |
| [`us-regulations/sanctions-detail`](../models/us-regulations/sanctions-detail.md) | Look up full details for a specific OFAC sanctions entry using its numeric identifier. Returns complete alias, address, program, and… | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fsanctions-detail#inspect) |
| [`us-regulations/sanctions-vessels`](../models/us-regulations/sanctions-vessels.md) | List and search OFAC-sanctioned vessels and aircraft by name, flag country, call sign, or sanctions program. | [$0.002501 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fsanctions-vessels#inspect) |
| [`us-regulations/search`](../models/us-regulations/search.md) | Search Federal Register documents across agencies, document categories, CFR titles, keywords, and publication dates. Returns matching… | [$0.033584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=us-regulations%2Fsearch#inspect) |

## Quick start

[Preview `us-regulations/agencies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=us-regulations%2Fagencies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/agencies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
