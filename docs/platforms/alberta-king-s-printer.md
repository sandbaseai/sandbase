# Alberta King's Printer API: 3 endpoints with pricing and code examples

Call 3 Alberta King's Printer endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kings-printer-alberta-ca/get-gazette-issue`](../models/kings-printer-alberta-ca/get-gazette-issue.md) | After list_gazette_issues. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kings-printer-alberta-ca%2Fget-gazette-issue#inspect) |
| [`kings-printer-alberta-ca/get-legislation`](../models/kings-printer-alberta-ca/get-legislation.md) | After search_legislation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kings-printer-alberta-ca%2Fget-legislation#inspect) |
| [`kings-printer-alberta-ca/list-gazette-issues`](../models/kings-printer-alberta-ca/list-gazette-issues.md) | To find which Gazette issues exist for a year and their ordinals before get_gazette_issue, or to get the Index of Regulations URL for the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kings-printer-alberta-ca%2Flist-gazette-issues#inspect) |

## Quick start

[Preview `kings-printer-alberta-ca/get-gazette-issue` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kings-printer-alberta-ca%2Fget-gazette-issue) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kings-printer-alberta-ca/get-gazette-issue", "issue": 10, "part": "1", "year": 1900}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
