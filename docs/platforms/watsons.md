# Watsons API: 1 endpoints with pricing and code examples

Call 1 Watsons endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`watsons/scrape/category`](../models/watsons/scrape/category.md) | Extract product listings from a Watsons category page URL, including names, prices and promotions. | [$0.021 per call](https://sandbaseai.github.io/cli/?model=watsons%2Fscrape%2Fcategory#inspect) |

## Quick start

[Preview `watsons/scrape/category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=watsons%2Fscrape%2Fcategory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "watsons/scrape/category", "url": "https://www.watsons.com.my/health-care/vitamins-minerals/c/110100"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
