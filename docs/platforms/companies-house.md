# Companies House API: 17 endpoints with pricing and code examples

Call 17 Companies House endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Companies House in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Companies%20House%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`companies-house/advanced-search`](../models/companies-house/advanced-search.md) | Search companies by name, free-text registered-office address, dates, status, type and one SIC code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fadvanced-search#inspect) |
| [`companies-house/alphabetical-search`](../models/companies-house/alphabetical-search.md) | Read an alphabetical window of company names with opaque previous/next cursors. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Falphabetical-search#inspect) |
| [`companies-house/charge`](../models/companies-house/charge.md) | Read a returned charge identifier, dates, status, entitled parties, particulars and filing links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fcharge#inspect) |
| [`companies-house/charges`](../models/companies-house/charges.md) | Read one company-charge page, optionally outstanding charges only. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fcharges#inspect) |
| [`companies-house/company`](../models/companies-house/company.md) | Read a company overview, deadlines, SICs, former names and available sections. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fcompany#inspect) |
| [`companies-house/disqualification`](../models/companies-house/disqualification.md) | Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fdisqualification#inspect) |
| [`companies-house/dissolved-search`](../models/companies-house/dissolved-search.md) | Search the historic 1989–2009 dissolved-company index by name, previous name or alphabetical window. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fdissolved-search#inspect) |
| [`companies-house/filing-document`](../models/companies-house/filing-document.md) | Return a stable public PDF filing link; optionally retrieve PDF bytes through validated redirects, capped at 5 MiB. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Ffiling-document#inspect) |
| [`companies-house/filings`](../models/companies-house/filings.md) | Read one filing-history page, optionally filtered by category, with annotations and stable document links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Ffilings#inspect) |
| [`companies-house/insolvency`](../models/companies-house/insolvency.md) | Read published insolvency cases for a company with an available insolvency page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Finsolvency#inspect) |
| [`companies-house/name-availability`](../models/companies-house/name-availability.md) | Read the source name-conflict check. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fname-availability#inspect) |
| [`companies-house/officer-appointments`](../models/companies-house/officer-appointments.md) | Read one page of appointments for an officer identifier returned by the website, optionally current appointments only. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fofficer-appointments#inspect) |
| [`companies-house/officers`](../models/companies-house/officers.md) | Read one company-officer page, including public appointment details; optionally current officers only. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fofficers#inspect) |
| [`companies-house/persons-with-significant-control`](../models/companies-house/persons-with-significant-control.md) | Read public PSC records, statements or explicit exemption information for a company. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fpersons-with-significant-control#inspect) |
| [`companies-house/psc-latest-part`](../models/companies-house/psc-latest-part.md) | To collect the statements, exemptions and late PSC filings in the latest daily snapshot part. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fpsc-latest-part#inspect) |
| [`companies-house/psc-status`](../models/companies-house/psc-status.md) | Before loading or refreshing a copy of the whole PSC register, to learn which daily snapshot is current, fetch its part files elsewhere… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fpsc-status#inspect) |
| [`companies-house/search`](../models/companies-house/search.md) | Search one page of public company, officer or disqualification results. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=companies-house%2Fsearch#inspect) |

## Quick start

[Preview `companies-house/advanced-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=companies-house%2Fadvanced-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/advanced-search", "name_includes": "TESCO"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
