# skills.sh API: 3 endpoints with pricing and code examples

Call 3 skills.sh endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`skills-sh/get-skill`](../models/skills-sh/get-skill.md) | Inspecting a specific agent skill's instructions, description, and CLI install command. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=skills-sh%2Fget-skill#inspect) |
| [`skills-sh/list-leaderboard`](../models/skills-sh/list-leaderboard.md) | Discovering the most-installed agent skills on skills.sh. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=skills-sh%2Flist-leaderboard#inspect) |
| [`skills-sh/search-skills`](../models/skills-sh/search-skills.md) | Finding reusable AI agent skills by framework, tool, or capability. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=skills-sh%2Fsearch-skills#inspect) |

## Quick start

[Preview `skills-sh/get-skill` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=skills-sh%2Fget-skill) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skills-sh/get-skill", "id": "vercel-labs/agent-skills/vercel-react-best-practices"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
