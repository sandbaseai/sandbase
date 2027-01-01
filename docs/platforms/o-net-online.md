# O*NET OnLine API: 7 endpoints with pricing and code examples

Call 7 O*NET OnLine endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`onetonline/crosswalk`](../models/onetonline/crosswalk.md) | Translate a military code (25B, 3D0X2), a SOC or DOT code, a degree program (CIP) or an apprenticeship or ESCO title into the civilian… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Fcrosswalk#inspect) |
| [`onetonline/get-employment-trends`](../models/onetonline/get-employment-trends.md) | Job outlook and demand questions: 'how many software developers work in Texas and how fast is it growing?' | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Fget-employment-trends#inspect) |
| [`onetonline/get-local-wages`](../models/onetonline/get-local-wages.md) | 'How much does a software developer make in California / near 94105?': state, metro and national salary ranges for an O*NET-SOC code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Fget-local-wages#inspect) |
| [`onetonline/get-occupation`](../models/onetonline/get-occupation.md) | Full occupation overview for a known O*NET-SOC code (from search_occupations) or a pasted onetonline.org /link/summary/ or /link/details/… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Fget-occupation#inspect) |
| [`onetonline/get-occupation-details`](../models/onetonline/get-occupation-details.md) | When get_occupation's summary lists are not enough: importance scores, complete lists (all technology examples), or the relatedness tier… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Fget-occupation-details#inspect) |
| [`onetonline/list-occupations`](../models/onetonline/list-occupations.md) | Browse or enumerate occupations in a job family (15 = Computer and Mathematical, 29 = Healthcare Practitioners) or at a preparation level… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Flist-occupations#inspect) |
| [`onetonline/search-occupations`](../models/onetonline/search-occupations.md) | Map a job title ('software engineer', 'RN', 'forklift driver') to its O*NET-SOC occupation code before get_occupation or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=onetonline%2Fsearch-occupations#inspect) |

## Quick start

[Preview `onetonline/crosswalk` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=onetonline%2Fcrosswalk) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "onetonline/crosswalk", "query": "25B", "system": "military"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
