# Ashby API: 3 endpoints with pricing and code examples

Call 3 Ashby endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ashby/board`](../models/ashby/board.md) | To confirm a board slug exists on Ashby and read the employer's name, teams and posting count before listing openings with jobs. | about $0.01 per call |
| [`ashby/job`](../models/ashby/job.md) | When you have a posting id from jobs (items[].id) or a pasted jobs.ashbyhq.com posting or /application URL and need the description,… | about $0.01 per call |
| [`ashby/jobs`](../models/ashby/jobs.md) | Start here with a board slug to enumerate openings. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ashby/board"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
