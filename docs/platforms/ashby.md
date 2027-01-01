# Ashby API: 3 endpoints with pricing and code examples

Call 3 Ashby endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ashby/board`](../models/ashby/board.md) | To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings with jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ashby%2Fboard#inspect) |
| [`ashby/job`](../models/ashby/job.md) | When you have a posting id from jobs (items[].id) or a pasted jobs.ashbyhq.com posting or /application URL and need the description,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ashby%2Fjob#inspect) |
| [`ashby/jobs`](../models/ashby/jobs.md) | Start here with a board slug to enumerate openings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ashby%2Fjobs#inspect) |

## Quick start

[Preview `ashby/board` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ashby%2Fboard) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/board", "board": "ashby"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
