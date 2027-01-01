# Regulations.gov API: 10 endpoints with pricing and code examples

Call 10 Regulations.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`regulations/agencies`](../models/regulations/agencies.md) | Turn an agency name into the `agency_id` filter value, or check whether an agency posts to regulations.gov at all. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fagencies#inspect) |
| [`regulations/comment`](../models/regulations/comment.md) | Read a comment found through `comments`. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fcomment#inspect) |
| [`regulations/comments`](../models/regulations/comments.md) | Enumerate who commented on a docket or document, then read a comment with `comment`. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fcomments#inspect) |
| [`regulations/docket`](../models/regulations/docket.md) | You have a docket id (from a Federal Register notice, `dockets`, `documents` or `federal_register_lookup`) and want its title, abstract,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fdocket#inspect) |
| [`regulations/docket-comment-counts`](../models/regulations/docket-comment-counts.md) | Get posted and received comment counts, basic metadata, and validity status for up to 10 Regulations.gov dockets by submitting an array of… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fdocket-comment-counts#inspect) |
| [`regulations/dockets`](../models/regulations/dockets.md) | Find the docket id for a rulemaking when you only know words from its title or the agency. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fdockets#inspect) |
| [`regulations/document`](../models/regulations/document.md) | Read a rule, proposed rule or notice you found via `documents` or `federal_register_lookup`: its files, dates and how many comments it drew. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fdocument#inspect) |
| [`regulations/documents`](../models/regulations/documents.md) | List what a docket contains, find the rule or proposed rule behind a Federal Register number, or find documents open for comment. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fdocuments#inspect) |
| [`regulations/federal-register-lookup`](../models/regulations/federal-register-lookup.md) | You start from a Federal Register citation and need the authoritative regulations.gov docket before calling `docket`, `documents` or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Ffederal-register-lookup#inspect) |
| [`regulations/regulatory-action`](../models/regulations/regulatory-action.md) | A docket or document carries a RIN and you want the rulemaking's agenda status and timetable. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=regulations%2Fregulatory-action#inspect) |

## Quick start

[Preview `regulations/agencies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=regulations%2Fagencies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "regulations/agencies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
