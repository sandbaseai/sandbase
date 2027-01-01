# CMS data.cms.gov API: 15 endpoints with pricing and code examples

Call 15 CMS data.cms.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-cms/clinician-procedure-volume-dialysis-facilities`](../models/data-cms/clinician-procedure-volume-dialysis-facilities.md) | Find Medicare-certified dialysis facilities and their CMS star ratings and modalities. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-dialysis-facilities#inspect) |
| [`data-cms/clinician-procedure-volume-dialysis-facility`](../models/data-cms/clinician-procedure-volume-dialysis-facility.md) | Look up a dialysis facility's CMS star rating and patient outcomes versus expected. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-dialysis-facility#inspect) |
| [`data-cms/clinician-procedure-volume-home-health-agencies`](../models/data-cms/clinician-procedure-volume-home-health-agencies.md) | Find Medicare-certified home health agencies and their CMS quality star ratings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-home-health-agencies#inspect) |
| [`data-cms/clinician-procedure-volume-home-health-agency`](../models/data-cms/clinician-procedure-volume-home-health-agency.md) | Look up a home health agency's CMS star rating, services and quality measures. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-home-health-agency#inspect) |
| [`data-cms/clinician-procedure-volume-hospital`](../models/data-cms/clinician-procedure-volume-hospital.md) | Look up a hospital's CMS star rating and how many of its measures are better, no different or worse than national rates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-hospital#inspect) |
| [`data-cms/clinician-procedure-volume-hospitals`](../models/data-cms/clinician-procedure-volume-hospitals.md) | Find Medicare-certified hospitals and their CMS overall star ratings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-hospitals#inspect) |
| [`data-cms/clinician-procedure-volume-nursing-home`](../models/data-cms/clinician-procedure-volume-nursing-home.md) | Look up a nursing home's CMS ratings, staffing, inspections and penalties. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-nursing-home#inspect) |
| [`data-cms/clinician-procedure-volume-nursing-homes`](../models/data-cms/clinician-procedure-volume-nursing-homes.md) | Find Medicare/Medicaid nursing homes and compare their CMS five-star ratings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-nursing-homes#inspect) |
| [`data-cms/clinician-procedure-volume-utilization`](../models/data-cms/clinician-procedure-volume-utilization.md) | Look up a clinician's reported Medicare procedure occurrences, not unique patients, quality or outcomes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fclinician-procedure-volume-utilization#inspect) |
| [`data-cms/drug-spending-drug-spending-datasets`](../models/data-cms/drug-spending-drug-spending-datasets.md) | Discover which drug spending datasets exist, their ids, current version and coverage before calling source_status, records_list or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fdrug-spending-drug-spending-datasets#inspect) |
| [`data-cms/drug-spending-records-get`](../models/data-cms/drug-spending-records-get.md) | Re-read one record returned by records_list, or look up a known drug/manufacturer/year such as… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fdrug-spending-records-get#inspect) |
| [`data-cms/drug-spending-records-list`](../models/data-cms/drug-spending-records-list.md) | Collect every row of a dataset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fdrug-spending-records-list#inspect) |
| [`data-cms/drug-spending-search`](../models/data-cms/drug-spending-search.md) | Questions about one drug or a few: "how much did Medicare spend on Eliquis in 2024", "how has Ozempic's cost per dose changed", "what does… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fdrug-spending-search#inspect) |
| [`data-cms/drug-spending-source-status`](../models/data-cms/drug-spending-source-status.md) | Decide whether a dataset has a new release since the last collection, or hand off the CSV URL, size and hash. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fdrug-spending-source-status#inspect) |
| [`data-cms/drug-spending-top`](../models/data-cms/drug-spending-top.md) | Questions about the top spenders or movers: "which drugs cost Medicare Part D the most in 2024", "which Part B drugs rose fastest in price… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cms%2Fdrug-spending-top#inspect) |

## Quick start

[Preview `data-cms/clinician-procedure-volume-dialysis-facilities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-cms%2Fclinician-procedure-volume-dialysis-facilities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-cms/clinician-procedure-volume-dialysis-facilities", "city": "ROCHESTER", "state": "MN"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
