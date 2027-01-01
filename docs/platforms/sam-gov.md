# SAM.gov API: 9 endpoints with pricing and code examples

Call 9 SAM.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sam-gov/detail`](../models/sam-gov/detail.md) | Fetch one US federal tender or solicitation (SAM.gov contract opportunity) by its 32-character notice id (the id in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fdetail#inspect) |
| [`sam-gov/entities-changes`](../models/sam-gov/entities-changes.md) | Collect registrations updated since the last run. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fentities-changes#inspect) |
| [`sam-gov/entities-get`](../models/sam-gov/entities-get.md) | You have UEIs or CAGE codes and want the registration records. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fentities-get#inspect) |
| [`sam-gov/entities-search`](../models/sam-gov/entities-search.md) | Find registrants by name, NAICS or state; use entities_get when you already have a UEI or CAGE. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fentities-search#inspect) |
| [`sam-gov/entities-status`](../models/sam-gov/entities-status.md) | Learn whether a new monthly entity extract was published and get its URL, size, hash and record count before downloading it elsewhere. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fentities-status#inspect) |
| [`sam-gov/exclusions-get`](../models/sam-gov/exclusions-get.md) | Look up one exclusion record, or check whether a registrant is excluded. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fexclusions-get#inspect) |
| [`sam-gov/exclusions-list`](../models/sam-gov/exclusions-list.md) | Collect every active exclusion, or one classification, in pages. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fexclusions-list#inspect) |
| [`sam-gov/exclusions-status`](../models/sam-gov/exclusions-status.md) | Check for a new daily exclusions snapshot before exclusions_list, or to pin a publication. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fexclusions-status#inspect) |
| [`sam-gov/search`](../models/sam-gov/search.md) | Search US federal procurement tenders on SAM.gov: open solicitations, RFPs, RFQs, sources sought, presolicitations, special notices and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sam-gov%2Fsearch#inspect) |

## Quick start

[Preview `sam-gov/detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sam-gov%2Fdetail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sam-gov/detail", "opportunity_id": "a9da8c51e84a4b72a9897a6f483845e3"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
