# IRS API: 13 endpoints with pricing and code examples

Call 13 IRS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`irs/form990-changes`](../models/irs/form990-changes.md) | Incremental collection: pass the last batch already collected; page until next_cursor is null. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fform990-changes#inspect) |
| [`irs/form990-get`](../models/irs/form990-get.md) | Look up one return (a funder's 990-PF with its grants and application info, or a 990 with Schedule I) when the OBJECT_ID is known from the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fform990-get#inspect) |
| [`irs/form990-list`](../models/irs/form990-list.md) | Bulk collection of grants paid by private foundations (form 990PF) or public charities (form 990, Schedule I) for one batch; page with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fform990-list#inspect) |
| [`irs/form990-status`](../models/irs/form990-status.md) | Before form990_list to learn the batch ids of a year, or between runs to see whether a new monthly batch appeared (publication_id changes). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fform990-status#inspect) |
| [`irs/forms-search`](../models/irs/forms-search.md) | Find the current or a prior-year PDF of a form, instruction or publication and when it was posted. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fforms-search#inspect) |
| [`irs/page-get`](../models/irs/page-get.md) | Get structured content, revision timestamps, language variants, and links from any irs.gov webpage by providing a full IRS URL or relative… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fpage-get#inspect) |
| [`irs/records-get`](../models/irs/records-get.md) | Look up one geography and AGI stub for a table and tax year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Frecords-get#inspect) |
| [`irs/records-list`](../models/irs/records-list.md) | Bulk collection of a table. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Frecords-list#inspect) |
| [`irs/site-search`](../models/irs/site-search.md) | Discover which IRS page, FAQ fact sheet or PDF covers a topic before reading it with page_get. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fsite-search#inspect) |
| [`irs/source-status`](../models/irs/source-status.md) | Before or between records_list runs, to learn the latest tax year per table and whether the publication changed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fsource-status#inspect) |
| [`irs/tac-offices`](../models/irs/tac-offices.md) | Find the nearest IRS walk-in offices for a place. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Ftac-offices#inspect) |
| [`irs/teos-get`](../models/irs/teos-get.md) | Check a charity's deductibility status and code, revocation and reinstatement dates, or list its filed 990-series returns with PDF links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fteos-get#inspect) |
| [`irs/teos-search`](../models/irs/teos-search.md) | Find a charity or exempt organization and its EIN, see which TEOS databases list it, or enumerate organizations by name fragment in a state. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=irs%2Fteos-search#inspect) |

## Quick start

[Preview `irs/form990-changes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=irs%2Fform990-changes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "irs/form990-changes", "after_batch": "2026_TEOS_XML_07A"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
