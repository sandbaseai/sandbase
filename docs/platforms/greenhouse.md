# Greenhouse API: 6 endpoints with pricing and code examples

Call 6 Greenhouse endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`greenhouse/board`](../models/greenhouse/board.md) | To confirm a board token exists on Greenhouse and read the employer's name and blurb before listing its openings with jobs or search. | about $0.01 per call |
| [`greenhouse/departments`](../models/greenhouse/departments.md) | To discover department ids for search or to see how openings spread across departments. | about $0.01 per call |
| [`greenhouse/job`](../models/greenhouse/job.md) | When you have a job post id from jobs or search, or a pasted job page URL, and need the description, departments or application questions. | about $0.01 per call |
| [`greenhouse/jobs`](../models/greenhouse/jobs.md) | Start here with a board token to enumerate every opening with id, title, location, requisition id, dates and the public job URL. | about $0.01 per call |
| [`greenhouse/offices`](../models/greenhouse/offices.md) | To discover office ids for search or to see where an employer is hiring. | about $0.01 per call |
| [`greenhouse/search`](../models/greenhouse/search.md) | When you need Greenhouse's own keyword search or a department/office filter, or the department of each post. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "greenhouse/board"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
