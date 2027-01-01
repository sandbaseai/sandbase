# Stepfun models API: 2 endpoints with pricing and code examples

Call 2 Stepfun models through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stepfun/step-5`](../models/stepfun/step-5.md) | Step 5 is StepFun's flagship model for agentic work, built on a sparse Mixture-of-Experts architecture with 27B active and 600B total… | [$1 input / $2.7 output per 1M tokens](https://sandbaseai.github.io/cli/?model=stepfun%2Fstep-5#inspect) |
| [`stepfun/step-5-preview`](../models/stepfun/step-5-preview.md) | Step 5 Preview is StepFun's flagship model for agentic work, built on a sparse Mixture-of-Experts architecture with 27B active and 600B… | [$1 input / $2.7 output per 1M tokens](https://sandbaseai.github.io/cli/?model=stepfun%2Fstep-5-preview#inspect) |

## Quick start

[Preview `stepfun/step-5` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stepfun%2Fstep-5) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepfun/step-5", "messages": [{"role": "user", "content": "Hello"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
