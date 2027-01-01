# ClinicalTrials.gov API: 5 endpoints with pricing and code examples

Call 5 ClinicalTrials.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`clinicaltrials/field-values`](../models/clinicaltrials/field-values.md) | You need the valid values of a registry field or the distribution of a field across all studies. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinicaltrials%2Ffield-values#inspect) |
| [`clinicaltrials/search`](../models/clinicaltrials/search.md) | Discover NCT numbers for a topic before calling study or study_dates; list trials by sponsor, status or location. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinicaltrials%2Fsearch#inspect) |
| [`clinicaltrials/study`](../models/clinicaltrials/study.md) | You have an NCT number (from search, a pasted clinicaltrials.gov/study URL or elsewhere) and need the full protocol, eligibility,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinicaltrials%2Fstudy#inspect) |
| [`clinicaltrials/study-dates`](../models/clinicaltrials/study-dates.md) | You already have NCT numbers and need to know whether their start and primary completion dates are actual or estimated, or their current… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinicaltrials%2Fstudy-dates#inspect) |
| [`clinicaltrials/suggest`](../models/clinicaltrials/suggest.md) | Normalize a drug, condition, sponsor or facility name to the spelling the registry uses before searching. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinicaltrials%2Fsuggest#inspect) |

## Quick start

[Preview `clinicaltrials/field-values` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=clinicaltrials%2Ffield-values) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/field-values", "fields": ["OverallStatus", "Phase"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
