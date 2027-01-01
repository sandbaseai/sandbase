# Federal Student Aid API: 3 endpoints with pricing and code examples

Call 3 Federal Student Aid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`studentaid/get-page`](../models/studentaid/get-page.md) | Reading structured guidance, eligibility rules, loan terms, or Data Center content from a studentaid.gov path or URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=studentaid%2Fget-page#inspect) |
| [`studentaid/list-data-center-reports`](../models/studentaid/list-data-center-reports.md) | Finding direct download links (.xls, .xlsx, .csv, .pdf) for FSA public datasets under studentaid.gov/data-center. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=studentaid%2Flist-data-center-reports#inspect) |
| [`studentaid/search-pages`](../models/studentaid/search-pages.md) | Find studentaid.gov page paths, URLs, and modification dates. Filter official sitemap records by keyword query, path section, and result… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=studentaid%2Fsearch-pages#inspect) |

## Quick start

[Preview `studentaid/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=studentaid%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "studentaid/get-page", "path": "understand-aid/types/loans"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
