# Companies House API: 17 endpoints with pricing and code examples

Call 17 Companies House endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`companies-house/advanced-search`](../models/companies-house/advanced-search.md) | Search companies by name, free-text registered-office address, dates, status, type and one SIC code. | about $0.01 per call |
| [`companies-house/alphabetical-search`](../models/companies-house/alphabetical-search.md) | Read an alphabetical window of company names with opaque previous/next cursors. | about $0.01 per call |
| [`companies-house/charge`](../models/companies-house/charge.md) | Read a returned charge identifier, dates, status, entitled parties, particulars and filing links. | about $0.01 per call |
| [`companies-house/charges`](../models/companies-house/charges.md) | Read one company-charge page, optionally outstanding charges only. | about $0.01 per call |
| [`companies-house/company`](../models/companies-house/company.md) | Read a company overview, deadlines, SICs, former names and available sections. | about $0.01 per call |
| [`companies-house/disqualification`](../models/companies-house/disqualification.md) | Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification. | about $0.01 per call |
| [`companies-house/dissolved-search`](../models/companies-house/dissolved-search.md) | Search the historic 1989–2009 dissolved-company index by name, previous name or alphabetical window. | about $0.01 per call |
| [`companies-house/filing-document`](../models/companies-house/filing-document.md) | Return a stable public PDF filing link; optionally retrieve PDF bytes through validated redirects, capped at 5 MiB. | about $0.01 per call |
| [`companies-house/filings`](../models/companies-house/filings.md) | Read one filing-history page, optionally filtered by category, with annotations and stable document links. | about $0.01 per call |
| [`companies-house/insolvency`](../models/companies-house/insolvency.md) | Read published insolvency cases for a company with an available insolvency page. | about $0.01 per call |
| [`companies-house/name-availability`](../models/companies-house/name-availability.md) | Read the source name-conflict check. | about $0.01 per call |
| [`companies-house/officer-appointments`](../models/companies-house/officer-appointments.md) | Read one page of appointments for an officer identifier returned by the website, optionally current appointments only. | about $0.01 per call |
| [`companies-house/officers`](../models/companies-house/officers.md) | Read one company-officer page, including public appointment details; optionally current officers only. | about $0.01 per call |
| [`companies-house/persons-with-significant-control`](../models/companies-house/persons-with-significant-control.md) | Read public PSC records, statements or explicit exemption information for a company. | about $0.01 per call |
| [`companies-house/psc-latest-part`](../models/companies-house/psc-latest-part.md) | To collect the statements, exemptions and late PSC filings in the latest daily snapshot part. | about $0.01 per call |
| [`companies-house/psc-status`](../models/companies-house/psc-status.md) | Before loading or refreshing a copy of the whole PSC register, to learn which daily snapshot is current, fetch its part files elsewhere… | about $0.01 per call |
| [`companies-house/search`](../models/companies-house/search.md) | Search one page of public company, officer or disqualification results. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/advanced-search"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
