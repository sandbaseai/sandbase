# Paycom API: 4 endpoints with pricing and code examples

Call 4 Paycom endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`paycomonline/board`](../models/paycomonline/board.md) | Start here with the employer's clientkey or a pasted paycomonline.net recruitment URL, to get the filter ids search accepts and to check… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=paycomonline%2Fboard#inspect) |
| [`paycomonline/job`](../models/paycomonline/job.md) | When you have a job_id from search or job_map, or a pasted https://www.paycomonline.net/v4/ats/web.php/portal/{clientkey}/jobs/{job_id} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=paycomonline%2Fjob#inspect) |
| [`paycomonline/job-map`](../models/paycomonline/job-map.md) | To see where an employer is hiring or to list all open postings in one call without paging; use job for details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=paycomonline%2Fjob-map#inspect) |
| [`paycomonline/search`](../models/paycomonline/search.md) | To list or search one employer's openings; get filter ids from board first. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=paycomonline%2Fsearch#inspect) |

## Quick start

[Preview `paycomonline/board` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=paycomonline%2Fboard) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "paycomonline/board", "clientkey": "870330F1FA6B5B9A3317D134FFAF1355"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
