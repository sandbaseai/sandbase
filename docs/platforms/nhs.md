# NHS API: 4 endpoints with pricing and code examples

Call 4 NHS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nhs-uk/get-page`](../models/nhs-uk/get-page.md) | When you have an nhs.uk URL or path and need its structured clinical guidance content. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nhs-uk%2Fget-page#inspect) |
| [`nhs-uk/list-conditions`](../models/nhs-uk/list-conditions.md) | To find NHS condition pages by name, keyword, or alphabetical letter. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nhs-uk%2Flist-conditions#inspect) |
| [`nhs-uk/list-medicines`](../models/nhs-uk/list-medicines.md) | To look up NHS medicines, dosages, and side-effect guidance links. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nhs-uk%2Flist-medicines#inspect) |
| [`nhs-uk/search-sitemap`](../models/nhs-uk/search-sitemap.md) | To find NHS sub-pages across conditions, medicines, symptoms, tests-and-treatments, or nhs-services. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nhs-uk%2Fsearch-sitemap#inspect) |

## Quick start

[Preview `nhs-uk/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nhs-uk%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nhs-uk/get-page", "url": "https://www.nhs.uk/conditions/abdominal-aortic-aneurysm/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
