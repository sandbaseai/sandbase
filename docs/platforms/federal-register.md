# Federal Register API: 10 endpoints with pricing and code examples

Call 10 Federal Register endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`federalregister/agencies`](../models/federalregister/agencies.md) | Resolving an agency name to the slug `search_documents` and `facet_counts` take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fagencies#inspect) |
| [`federalregister/facet-counts`](../models/federalregister/facet-counts.md) | Sizing a query before paging, splitting a large result set into date windows (the search caps at 50 pages) or seeing which agencies post… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Ffacet-counts#inspect) |
| [`federalregister/get-agency`](../models/federalregister/get-agency.md) | Agency detail or resolving a numeric agency id (as in `search_conditions.agency_ids`) to its slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fget-agency#inspect) |
| [`federalregister/get-document`](../models/federalregister/get-document.md) | Deadlines and full metadata for a document found by `search_documents`, `issue_toc` or `public_inspection_current`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fget-document#inspect) |
| [`federalregister/get-document-text`](../models/federalregister/get-document-text.md) | Reading the body of a rule or notice (requirements, deadlines, addresses) after locating it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fget-document-text#inspect) |
| [`federalregister/get-public-inspection-document`](../models/federalregister/get-public-inspection-document.md) | Detail for a document listed by `public_inspection_current`, or the filing record of an already published document. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fget-public-inspection-document#inspect) |
| [`federalregister/issue-toc`](../models/federalregister/issue-toc.md) | Everything published on a given day, by agency; `not_found` on days without an issue (weekends, federal holidays). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fissue-toc#inspect) |
| [`federalregister/public-inspection-current`](../models/federalregister/public-inspection-current.md) | Seeing tomorrow's rules and notices before they are published. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fpublic-inspection-current#inspect) |
| [`federalregister/search-documents`](../models/federalregister/search-documents.md) | Finding rules, proposed rules and notices on a subject or from an agency, monitoring open comment periods (`comment_date_from` = today) or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fsearch-documents#inspect) |
| [`federalregister/suggested-searches`](../models/federalregister/suggested-searches.md) | Discovering well-defined regulatory topics (airworthiness directives, broadband policy, ...) and the filters the site uses for them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalregister%2Fsuggested-searches#inspect) |

## Quick start

[Preview `federalregister/agencies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=federalregister%2Fagencies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "federalregister/agencies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
