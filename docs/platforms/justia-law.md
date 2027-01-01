# Justia Law API: 4 endpoints with pricing and code examples

Call 4 Justia Law endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`law-justia/opinions-case-opinion`](../models/law-justia/opinions-case-opinion.md) | The user pasted or names a law.justia.com/cases/ opinion URL and wants the decision's metadata or text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-justia%2Fopinions-case-opinion#inspect) |
| [`law-justia/statutes-states`](../models/law-justia/statutes-states.md) | List the jurisdictions this workflow can read statutes for: all 50 states, DC, Puerto Rico, Guam and the U.S. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=law-justia%2Fstatutes-states#inspect) |
| [`law-justia/statutes-statute-browse`](../models/law-justia/statutes-statute-browse.md) | List one level of a state's statutory code on Justia: the codes/titles of the newest edition when `path` is omitted, otherwise the parts,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-justia%2Fstatutes-statute-browse#inspect) |
| [`law-justia/statutes-statute-section`](../models/law-justia/statutes-statute-section.md) | Current text of one statute section from Justia, identified by a pasted law.justia.com/codes/ section `url`, by `state` plus Justia codes… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-justia%2Fstatutes-statute-section#inspect) |

## Quick start

[Preview `law-justia/opinions-case-opinion` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=law-justia%2Fopinions-case-opinion) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "law-justia/opinions-case-opinion", "url": "https://law.justia.com/cases/florida/second-district-court-of-appeal/2012/2d11-3871.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
