# NIH RePORTER API: 7 endpoints with pricing and code examples

Call 7 NIH RePORTER endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`reporter-nih/project`](../models/reporter-nih/project.md) | Read the abstract and funding detail of a grant found with search_projects, or resolve a pasted reporter.nih.gov project link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Fproject#inspect) |
| [`reporter-nih/publications`](../models/reporter-nih/publications.md) | List the papers a grant produced; fetch their titles and abstracts from PubMed with the PMIDs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Fpublications#inspect) |
| [`reporter-nih/records-changes`](../models/reporter-nih/records-changes.md) | Incremental collection: what RePORTER added since the last run (date_added is from 2011-01-01 onward). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Frecords-changes#inspect) |
| [`reporter-nih/records-get`](../models/reporter-nih/records-get.md) | Re-read or verify one record from records_list or records_changes by its RePORTER id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Frecords-get#inspect) |
| [`reporter-nih/records-list`](../models/reporter-nih/records-list.md) | Collect every award of one fiscal year and institute for a downstream table; page with continuation until meta.page.continuation is… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Frecords-list#inspect) |
| [`reporter-nih/search-projects`](../models/reporter-nih/search-projects.md) | Find NIH grants for a topic, a researcher or an institution; get appl_id for project and core_project_num for publications. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Fsearch-projects#inspect) |
| [`reporter-nih/source-status`](../models/reporter-nih/source-status.md) | Before and between records_list pages, to see whether the segment moved; to plan FY x IC segments; to hand bulk ExPORTER files to a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=reporter-nih%2Fsource-status#inspect) |

## Quick start

[Preview `reporter-nih/project` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=reporter-nih%2Fproject) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reporter-nih/project", "appl_id": 11171443}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
