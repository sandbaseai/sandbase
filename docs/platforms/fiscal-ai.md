# Fiscal.ai API: 34 endpoints with pricing and code examples

Call 34 Fiscal.ai endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`fiscal-ai/company-list`](../models/fiscal-ai/company-list.md) | Call to discover what is covered, or to resolve names to identifiers when you do not already have a ticker. | about $0.001 per call |
| [`fiscal-ai/company-profile`](../models/fiscal-ai/company-profile.md) | Call first when starting from a company name or ticker: it returns every other identifier, so one call here makes the rest of this… | about $0.06 per call |
| [`fiscal-ai/company-segments-and-kpis`](../models/fiscal-ai/company-segments-and-kpis.md) | Call for the numbers a business is actually run on - segment revenue, units, subscribers - which never reach the three statements. | about $0.06 per call |
| [`fiscal-ai/company-shares-outstanding`](../models/fiscal-ai/company-shares-outstanding.md) | Call when a per-share figure has to be computed, or when a dual-class structure means the headline share count is misleading. | about $0.06 per call |
| [`fiscal-ai/events-calendar`](../models/fiscal-ai/events-calendar.md) | Call to answer who reports when. | about $0.03 per call |
| [`fiscal-ai/events-ir-events`](../models/fiscal-ai/events-ir-events.md) | Call to find what exists for a quarter before asking for any of it - the deck, the release, the report, the transcript. | about $0.06 per call |
| [`fiscal-ai/events-transcript`](../models/fiscal-ai/events-transcript.md) | Call for what was said on the call, attributed and timed. | about $0.06 per call |
| [`fiscal-ai/filings-list`](../models/fiscal-ai/filings-list.md) | Call to find out what exists and when it was filed, and to get the document links. | about $0.03 per call |
| [`fiscal-ai/financials-adjusted-metrics`](../models/fiscal-ai/financials-adjusted-metrics.md) | Call when comparing against analyst estimates or consensus, which are quoted on an adjusted basis rather than a GAAP one. | about $0.06 per call |
| [`fiscal-ai/financials-balance-sheet`](../models/fiscal-ai/financials-balance-sheet.md) | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. | about $0.002 per call |
| [`fiscal-ai/financials-balance-sheet-as-reported`](../models/fiscal-ai/financials-balance-sheet-as-reported.md) | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so two companies cannot… | about $0.06 per call |
| [`fiscal-ai/financials-cash-flow-statement`](../models/fiscal-ai/financials-cash-flow-statement.md) | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. | about $0.002 per call |
| [`fiscal-ai/financials-cash-flow-statement-as-reported`](../models/fiscal-ai/financials-cash-flow-statement-as-reported.md) | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so two companies cannot… | about $0.06 per call |
| [`fiscal-ai/financials-income-statement`](../models/fiscal-ai/financials-income-statement.md) | Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers. | about $0.002 per call |
| [`fiscal-ai/financials-income-statement-as-reported`](../models/fiscal-ai/financials-income-statement-as-reported.md) | Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so two companies cannot… | about $0.06 per call |
| [`fiscal-ai/fund-letters-companies`](../models/fiscal-ai/fund-letters-companies.md) | Call to find which companies professional investors are actually writing about, and how heavily, before asking what they said. | about $0.03 per call |
| [`fiscal-ai/fund-letters-company`](../models/fiscal-ai/fund-letters-company.md) | Call for the qualitative case on a company as professional investors put it, with the stance and conviction attached. | about $0.03 per call |
| [`fiscal-ai/fund-letters-detail`](../models/fiscal-ai/fund-letters-detail.md) | Call for what one letter actually argued. | about $0.03 per call |
| [`fiscal-ai/fund-letters-investor`](../models/fiscal-ai/fund-letters-investor.md) | Call to understand how a firm invests before weighting what it says about a company. | about $0.03 per call |
| [`fiscal-ai/fund-letters-investors`](../models/fiscal-ai/fund-letters-investors.md) | Call to find the investorId for a firm, or to pick firms by style or sector focus before reading any letters. | about $0.03 per call |
| [`fiscal-ai/fund-letters-list`](../models/fiscal-ai/fund-letters-list.md) | Call to see what was published in a quarter. | about $0.03 per call |
| [`fiscal-ai/metrics-ratios-list`](../models/fiscal-ai/metrics-ratios-list.md) | Call to find a ratio id before requesting a series, and to check `hasDailyData` before asking for a daily one - not every ratio has it. | about $0.001 per call |
| [`fiscal-ai/metrics-standardized`](../models/fiscal-ai/metrics-standardized.md) | Call to find the standardized metric id for a concept before requesting statements, rather than guessing at a name. | about $0.001 per call |
| [`fiscal-ai/metrics-standardized-by-template`](../models/fiscal-ai/metrics-standardized-by-template.md) | Call rather than the full list when the template is already known - it is the only place the prose definition and the sub-component… | about $0.001 per call |
| [`fiscal-ai/ownership-holder-holdings`](../models/fiscal-ai/ownership-holder-holdings.md) | Call to read ownership from the investor's end rather than the company's - what a fund holds and how it is weighted. | about $0.03 per call |
| [`fiscal-ai/ownership-holders-list`](../models/fiscal-ai/ownership-holders-list.md) | Call to resolve an institution's name to the holder id that ownership/holder-holdings needs. | about $0.001 per call |
| [`fiscal-ai/ownership-insider-holders`](../models/fiscal-ai/ownership-insider-holders.md) | Call for the current standing position of officers and directors, including holdings held through trusts and other vehicles. | about $0.03 per call |
| [`fiscal-ai/ownership-insider-transactions`](../models/fiscal-ai/ownership-insider-transactions.md) | Call to see insider activity over time. | about $0.03 per call |
| [`fiscal-ai/ownership-institutional-holders`](../models/fiscal-ai/ownership-institutional-holders.md) | Call to see who institutionally owns a company and who moved last quarter. | about $0.03 per call |
| [`fiscal-ai/prices-daily`](../models/fiscal-ai/prices-daily.md) | Call for a daily close series. | about $0.002 per call |
| [`fiscal-ai/prices-intraday`](../models/fiscal-ai/prices-intraday.md) | Call when the question is about movement within a session - a reaction to an announcement, say. | about $0.03 per call |
| [`fiscal-ai/prices-splits`](../models/fiscal-ai/prices-splits.md) | Call to explain a discontinuity, or to reconcile against a price series from elsewhere that is not split-adjusted. | about $0.03 per call |
| [`fiscal-ai/ratios-daily`](../models/fiscal-ai/ratios-daily.md) | Call when the question is how a ratio moved between reporting dates rather than what it was at them. | about $0.03 per call |
| [`fiscal-ai/ratios-series`](../models/fiscal-ai/ratios-series.md) | Call for valuation, margin and leverage ratios already computed against the reported statements, rather than recomputing them from… | about $0.03 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-list"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
