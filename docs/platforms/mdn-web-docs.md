# MDN Web Docs API: 6 endpoints with pricing and code examples

Call 6 MDN Web Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`developer-mozilla/get-blog-post`](../models/developer-mozilla/get-blog-post.md) | Read a post found with list_blog_posts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-mozilla%2Fget-blog-post#inspect) |
| [`developer-mozilla/get-browser-compat`](../models/developer-mozilla/get-browser-compat.md) | Get browser support matrices, implementation flags, and standardization status for web features by providing an MDN browser compatibility… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-mozilla%2Fget-browser-compat#inspect) |
| [`developer-mozilla/get-document`](../models/developer-mozilla/get-document.md) | Read the official documentation for a slug or URL from search (or a known MDN URL) for a deep dive; follow `browser_compat_keys` into… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-mozilla%2Fget-document#inspect) |
| [`developer-mozilla/get-document-metadata`](../models/developer-mozilla/get-document-metadata.md) | Check a page's translations, last change or source file, or resolve a redirecting slug to its canonical URL, without downloading the body. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-mozilla%2Fget-document-metadata#inspect) |
| [`developer-mozilla/list-blog-posts`](../models/developer-mozilla/list-blog-posts.md) | Browse or paginate MDN's official blog; pass a `slug` to get_blog_post. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-mozilla%2Flist-blog-posts#inspect) |
| [`developer-mozilla/search`](../models/developer-mozilla/search.md) | Start here to find the documentation page for a topic (WebSocket, proxy, CSP, an HTTP header...); pass a result's `slug` or `url` to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-mozilla%2Fsearch#inspect) |

## Quick start

[Preview `developer-mozilla/get-blog-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=developer-mozilla%2Fget-blog-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "developer-mozilla/get-blog-post", "slug": "introducing-mdn-mcp-server"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
