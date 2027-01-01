# MOFCOM API: 4 endpoints with pricing and code examples

Call 4 MOFCOM endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mofcom-gov-cn/get-regulation`](../models/mofcom-gov-cn/get-regulation.md) | Full text of a MOFCOM order, rule, announcement or notice given its article URL from search_regulations, list_rules or list_policy_releases. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mofcom-gov-cn%2Fget-regulation#inspect) |
| [`mofcom-gov-cn/list-policy-releases`](../models/mofcom-gov-cn/list-policy-releases.md) | Latest MOFCOM policy documents in reverse chronological order; feed url into get_regulation for the full text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mofcom-gov-cn%2Flist-policy-releases#inspect) |
| [`mofcom-gov-cn/list-rules`](../models/mofcom-gov-cn/list-rules.md) | Enumerate or find current MOFCOM departmental rules (部门规章) by title; feed url into get_regulation for the consolidated text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mofcom-gov-cn%2Flist-rules#inspect) |
| [`mofcom-gov-cn/search-regulations`](../models/mofcom-gov-cn/search-regulations.md) | Discovery of MOFCOM orders, rules and normative documents by keyword; feed the returned url into get_regulation for the full text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mofcom-gov-cn%2Fsearch-regulations#inspect) |

## Quick start

[Preview `mofcom-gov-cn/get-regulation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mofcom-gov-cn%2Fget-regulation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mofcom-gov-cn/get-regulation", "url": "https://www.mofcom.gov.cn/zfxxgk/zc/gz/art/2021/art_4609031b73ad45e6a855df6fb3ea742d.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
