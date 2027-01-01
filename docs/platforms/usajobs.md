# USAJOBS API: 5 endpoints with pricing and code examples

Call 5 USAJOBS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`usajobs/get-announcement`](../models/usajobs/get-announcement.md) | You have a USAJOBS control number or a https://www.usajobs.gov/job/<id> link and need the posting's salary, grade, requirements or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usajobs%2Fget-announcement#inspect) |
| [`usajobs/lookup-agencies`](../models/usajobs/lookup-agencies.md) | You need the agency or department code for search_announcements or salary_summary, for example the code for the National Park Service or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usajobs%2Flookup-agencies#inspect) |
| [`usajobs/lookup-occupational-series`](../models/usajobs/lookup-occupational-series.md) | You need the series code for an occupation (for example 'nurse' or 'cybersecurity') before searching announcements or summarizing… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usajobs%2Flookup-occupational-series#inspect) |
| [`usajobs/salary-summary`](../models/usajobs/salary-summary.md) | You need typical federal salary for an occupation, for example the salary range of 2210 IT jobs posted in 2025, optionally for one agency,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usajobs%2Fsalary-summary#inspect) |
| [`usajobs/search-announcements`](../models/usajobs/search-announcements.md) | You need federal job postings for an occupation, agency or time window, for example 2210 IT jobs at an agency, postings that opened last… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usajobs%2Fsearch-announcements#inspect) |

## Quick start

[Preview `usajobs/get-announcement` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=usajobs%2Fget-announcement) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usajobs/get-announcement", "control_number": "826151900"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
