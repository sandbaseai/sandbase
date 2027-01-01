# SEC EDGAR API: 27 endpoints with pricing and code examples

Call 27 SEC EDGAR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search SEC EDGAR in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22SEC%20EDGAR%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sec-edgar/companies-get`](../models/sec-edgar/companies-get.md) | A single filer's profile or its complete filing history page by page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fcompanies-get#inspect) |
| [`sec-edgar/companies-list`](../models/sec-edgar/companies-list.md) | Bulk collection of every listed filer's profile. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fcompanies-list#inspect) |
| [`sec-edgar/companies-status`](../models/sec-edgar/companies-status.md) | Before a bulk run of companies_list, or to detect that the ticker index changed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fcompanies-status#inspect) |
| [`sec-edgar/company`](../models/sec-edgar/company.md) | Resolve a ticker, CIK or company name to its EDGAR filer profile: CIK, name, tickers, exchanges, SIC, filer category, state of… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fcompany#inspect) |
| [`sec-edgar/concept`](../models/sec-edgar/concept.md) | Every reported value of one XBRL concept for a filer (Revenues, NetIncomeLoss, Assets, EarningsPerShareDiluted ...) straight from the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fconcept#inspect) |
| [`sec-edgar/daily-index-changes`](../models/sec-edgar/daily-index-changes.md) | Incremental collection of new filings since a date; filter forms and 8-K items for M&A events. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fdaily-index-changes#inspect) |
| [`sec-edgar/daily-index-get`](../models/sec-edgar/daily-index-get.md) | Details of one accession seen in daily_index_list or daily_index_changes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fdaily-index-get#inspect) |
| [`sec-edgar/daily-index-list`](../models/sec-edgar/daily-index-list.md) | Collect every filing of a business day, or the day's 8-Ks with given items. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fdaily-index-list#inspect) |
| [`sec-edgar/daily-index-status`](../models/sec-edgar/daily-index-status.md) | To learn which day's index exists before daily_index_list, or to pin a publication. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fdaily-index-status#inspect) |
| [`sec-edgar/facts-list`](../models/sec-edgar/facts-list.md) | Bulk collection of a filer's financial facts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Ffacts-list#inspect) |
| [`sec-edgar/facts-status`](../models/sec-edgar/facts-status.md) | Before paging facts_list for a CIK, or to detect that a filer's facts changed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Ffacts-status#inspect) |
| [`sec-edgar/filing`](../models/sec-edgar/filing.md) | One filing by accession number: its submission metadata (form, dates, 8-K items) and every document in the filing folder with size and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Ffiling#inspect) |
| [`sec-edgar/filings`](../models/sec-edgar/filings.md) | List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and filing date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Ffilings#inspect) |
| [`sec-edgar/form-d`](../models/sec-edgar/form-d.md) | After form_d_search, or with an accession number from a Form D link: how much a startup or fund raised or is raising, who runs it, which… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fform-d#inspect) |
| [`sec-edgar/form-d-search`](../models/sec-edgar/form-d-search.md) | Private fundraising disclosed to the SEC: which startups or funds filed a Form D this week, a company's Form D history (pass cik), recent… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fform-d-search#inspect) |
| [`sec-edgar/holdings-13f`](../models/sec-edgar/holdings-13f.md) | Form 13F-HR holdings of an institutional investment manager: every position from the XML information table (issuer, class, CUSIP, value,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fholdings-13f#inspect) |
| [`sec-edgar/insider-transactions-get`](../models/sec-edgar/insider-transactions-get.md) | To read one filing's complete structured content, footnotes included, after insider_transactions_list. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Finsider-transactions-get#inspect) |
| [`sec-edgar/insider-transactions-list`](../models/sec-edgar/insider-transactions-list.md) | To collect every insider transaction of a quarter in order, or to dump one raw table (DERIV_TRANS, NONDERIV_HOLDING, FOOTNOTES ...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Finsider-transactions-list#inspect) |
| [`sec-edgar/insider-transactions-status`](../models/sec-edgar/insider-transactions-status.md) | To learn which quarters exist and whether a quarter was re-posted before insider_transactions_list, or to hand the file URL to a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Finsider-transactions-status#inspect) |
| [`sec-edgar/ownership-13d13g-changes`](../models/sec-edgar/ownership-13d13g-changes.md) | To catch up on every 13D/13G filed since a date without re-reading whole days. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fownership-13d13g-changes#inspect) |
| [`sec-edgar/ownership-13d13g-get`](../models/sec-edgar/ownership-13d13g-get.md) | To read one filing's reporting persons and ownership figures when its accession is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fownership-13d13g-get#inspect) |
| [`sec-edgar/ownership-13d13g-list`](../models/sec-edgar/ownership-13d13g-list.md) | To collect every 13D/13G filed on a day; follow next_cursor until has_more is false. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fownership-13d13g-list#inspect) |
| [`sec-edgar/ownership-13d13g-status`](../models/sec-edgar/ownership-13d13g-status.md) | To learn which day's index exists and how many 13D/13G filings it holds before ownership_13d13g_list, or to pin a publication. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fownership-13d13g-status#inspect) |
| [`sec-edgar/product-revenue`](../models/sec-edgar/product-revenue.md) | Reported sales of a named drug or product (Keytruda, Opdivo, Enhertu, Trikafta) by quarter, half-year or year as the company filed them… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fproduct-revenue#inspect) |
| [`sec-edgar/search`](../models/sec-edgar/search.md) | Primary-source deal terms across companies: licensing, collaboration, merger and acquisition agreements as filed, with upfront, milestone,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fsearch#inspect) |
| [`sec-edgar/sections`](../models/sec-edgar/sections.md) | Item sections of a 10-K or 10-Q as plain text: Item 1 Business, 1A Risk Factors, 7 MD&A, 8 Financial Statements and so on (10-Q items… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sec-edgar%2Fsections#inspect) |
| [`sec/filings`](../models/sec/filings.md) | List a public company's SEC EDGAR filings - form type, filing date, accession number, and document links - by ticker, company name, or… | [variable (reference: $0.00132)](https://sandbaseai.github.io/cli/?model=sec%2Ffilings#inspect) |

## Quick start

[Preview `sec-edgar/companies-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sec-edgar%2Fcompanies-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/companies-get", "cik": "320193"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
