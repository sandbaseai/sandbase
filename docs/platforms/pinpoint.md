# Pinpoint API: 2 endpoints with pricing and code examples

Call 2 Pinpoint endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pinpointhq/application-questions`](../models/pinpointhq/application-questions.md) | When you have a posting_uuid or job_id (from postings) or a pasted posting URL and need the application fields a candidate must answer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pinpointhq%2Fapplication-questions#inspect) |
| [`pinpointhq/postings`](../models/pinpointhq/postings.md) | Get active job postings, departments, and locations from an employer's Pinpoint careers site using a site URL or slug, with optional… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pinpointhq%2Fpostings#inspect) |

## Quick start

[Preview `pinpointhq/application-questions` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pinpointhq%2Fapplication-questions) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinpointhq/application-questions", "employer": "hirasmus", "posting_uuid": "46baecd6-8355-4a10-829b-7b7d75667686"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
