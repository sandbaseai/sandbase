# Freelancer API: 2 endpoints with pricing and code examples

Call 2 Freelancer endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`freelancer/get-project`](../models/freelancer/get-project.md) | After search_projects returned a project, or when the user pastes a freelancer.com/projects/ URL, to read the full brief, when it was… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freelancer%2Fget-project#inspect) |
| [`freelancer/search-projects`](../models/freelancer/search-projects.md) | Finding freelance work or customer requests on Freelancer.com: projects for a skill or keyword, small fixed-price jobs, German or other… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=freelancer%2Fsearch-projects#inspect) |

## Quick start

[Preview `freelancer/get-project` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=freelancer%2Fget-project) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "freelancer/get-project", "url": "https://www.freelancer.com/projects/javascript-website-design/website-overhaul-for-skincare-website"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
