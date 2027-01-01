# Cornell LII API: 4 endpoints with pricing and code examples

Call 4 Cornell LII endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`law-cornell-edu/get-cfr-section`](../models/law-cornell-edu/get-cfr-section.md) | Get CFR section body text in Markdown, headings, and metadata by providing a standard citation string, Cornell LII URL, or title and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-cornell-edu%2Fget-cfr-section#inspect) |
| [`law-cornell-edu/get-state-regulation`](../models/law-cornell-edu/get-state-regulation.md) | Pull state administrative regulations in Markdown with citations, breadcrumbs, and amendment notes using an LII URL or a state slug and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-cornell-edu%2Fget-state-regulation#inspect) |
| [`law-cornell-edu/get-us-code-section`](../models/law-cornell-edu/get-us-code-section.md) | Get United States Code section text in Markdown and statutory metadata using a legal citation, title and section number, or Cornell LII URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-cornell-edu%2Fget-us-code-section#inspect) |
| [`law-cornell-edu/list-contents`](../models/law-cornell-edu/list-contents.md) | To navigate: list the sections of 25 U.S.C. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-cornell-edu%2Flist-contents#inspect) |

## Quick start

[Preview `law-cornell-edu/get-cfr-section` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=law-cornell-edu%2Fget-cfr-section) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "law-cornell-edu/get-cfr-section", "citation": "26 CFR 1.1502-13"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
