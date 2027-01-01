# Google Blog API: 3 endpoints with pricing and code examples

Call 3 Google Blog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`blog-google/get-post`](../models/blog-google/get-post.md) | To read a Google announcement or blog post someone linked from blog.google, such as a Gemini, Pixel, Search or Android launch post, a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=blog-google%2Fget-post#inspect) |
| [`blog-google/list-posts`](../models/blog-google/list-posts.md) | To see what Google announced recently, or since a date, overall, in one product area or section (Gemini, AI, Search, Android, Security),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=blog-google%2Flist-posts#inspect) |
| [`blog-google/search-posts`](../models/blog-google/search-posts.md) | To find a Google announcement when you know words from its headline or topic and roughly when it came out (for example 'Gemini 4 Argon' in… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=blog-google%2Fsearch-posts#inspect) |

## Quick start

[Preview `blog-google/get-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=blog-google%2Fget-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "blog-google/get-post", "url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
