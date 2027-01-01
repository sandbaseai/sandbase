# Company Registry API: 16 endpoints with pricing and code examples

Call 16 Company Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Company Registry in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Company%20Registry%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`company-registry/bic-lookup`](../models/company-registry/bic-lookup.md) | Look up company profiles and legal entity details associated with a SWIFT or BIC code. Returns organization status, addresses, LEIs, and… | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fbic-lookup#inspect) |
| [`company-registry/charges`](../models/company-registry/charges.md) | List registered mortgages and charges for a UK company using its official company number. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fcharges#inspect) |
| [`company-registry/commercial-register`](../models/company-registry/commercial-register.md) | Look up official Czech Commercial Register records for an entity using its identification number. Returns capital amounts, share… | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fcommercial-register#inspect) |
| [`company-registry/companies-by-country`](../models/company-registry/companies-by-country.md) | List legal entities, funds, and branches registered with a Legal Entity Identifier in a specified country. Accepts a two-letter country… | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fcompanies-by-country#inspect) |
| [`company-registry/corporate-hierarchy`](../models/company-registry/corporate-hierarchy.md) | List direct or ultimate parent companies or subsidiaries for an organization using its 20-character Legal Entity Identifier (LEI). | [$0.048 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fcorporate-hierarchy#inspect) |
| [`company-registry/detail`](../models/company-registry/detail.md) | Look up an official company profile from an international or national register using its registration number. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fdetail#inspect) |
| [`company-registry/filings`](../models/company-registry/filings.md) | List historical filings for a United Kingdom company using its official company number. Results include submission dates, form categories,… | [$0.03 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Ffilings#inspect) |
| [`company-registry/finland-search`](../models/company-registry/finland-search.md) | Search Finnish companies by name, municipality, or industry classification. Returns company identifiers, operational status, addresses,… | [$0.038395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Ffinland-search#inspect) |
| [`company-registry/legal-forms`](../models/company-registry/legal-forms.md) | List ISO 20275 entity legal form codes and jurisdictional metadata, or look up a specific four-character form code. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Flegal-forms#inspect) |
| [`company-registry/lei-issuers`](../models/company-registry/lei-issuers.md) | List accredited Legal Entity Identifier (LEI) issuers along with their identification codes, accreditation dates, and official portals.… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Flei-issuers#inspect) |
| [`company-registry/lei-lookup`](../models/company-registry/lei-lookup.md) | Look up a company's Legal Entity Identifier (LEI) using its national registration number. Returns LEI records alongside the entity name,… | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Flei-lookup#inspect) |
| [`company-registry/officers`](../models/company-registry/officers.md) | List registered directors, secretaries, and corporate officers for UK and French entities using an official company identifier. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fofficers#inspect) |
| [`company-registry/registration-authorities`](../models/company-registry/registration-authorities.md) | List global business registries and their authority codes, or look up details for a specific registration authority. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fregistration-authorities#inspect) |
| [`company-registry/search`](../models/company-registry/search.md) | Search registered companies by name across global and regional business registers. Returns up to 10 matching entities per page with… | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fsearch#inspect) |
| [`company-registry/securities`](../models/company-registry/securities.md) | List International Securities Identification Numbers linked to a Legal Entity Identifier, or look up the entity behind a specific security… | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Fsecurities#inspect) |
| [`company-registry/trade-licenses`](../models/company-registry/trade-licenses.md) | List active and historical trade licences for a Czech company or sole trader using its official registration number. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=company-registry%2Ftrade-licenses#inspect) |

## Quick start

[Preview `company-registry/bic-lookup` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=company-registry%2Fbic-lookup) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/bic-lookup", "bic": "DEUTDEFFXXX"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
