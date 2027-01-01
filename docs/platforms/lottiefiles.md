# LottieFiles API: 4 endpoints with pricing and code examples

Call 4 LottieFiles endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lottiefiles/get-animation`](../models/lottiefiles/get-animation.md) | Inspecting a specific LottieFiles animation's JSON/dotLottie URLs, frame rate, file size, likes, downloads, and creator profile. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lottiefiles%2Fget-animation#inspect) |
| [`lottiefiles/list-animations`](../models/lottiefiles/list-animations.md) | Discovering curated featured animations, top popular assets, or newly published community animations. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lottiefiles%2Flist-animations#inspect) |
| [`lottiefiles/list-trending-searches`](../models/lottiefiles/list-trending-searches.md) | Monitoring popular motion design search trends on LottieFiles. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lottiefiles%2Flist-trending-searches#inspect) |
| [`lottiefiles/search-animations`](../models/lottiefiles/search-animations.md) | Finding free Lottie JSON/dotLottie animations, preview GIFs, and creator metadata by topic or UI state. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lottiefiles%2Fsearch-animations#inspect) |

## Quick start

[Preview `lottiefiles/get-animation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lottiefiles%2Fget-animation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lottiefiles/get-animation", "id": 1527168}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
