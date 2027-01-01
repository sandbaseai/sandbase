# Docker Hub API: 8 endpoints with pricing and code examples

Call 8 Docker Hub endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hub-docker/get-image-vulnerability-summary`](../models/hub-docker/get-image-vulnerability-summary.md) | Check how many known vulnerabilities a specific image digest carries before pulling it; pair with `get_tag` to go from a tag name to its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Fget-image-vulnerability-summary#inspect) |
| [`hub-docker/get-namespace`](../models/hub-docker/get-namespace.md) | Look up profile metadata for any Docker Hub user or organization by namespace, including verification badges, company details, and account… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Fget-namespace#inspect) |
| [`hub-docker/get-repository`](../models/hub-docker/get-repository.md) | Read one image's metadata and README after finding it with `search_images`, or when the user gives a Docker Hub repository name or URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Fget-repository#inspect) |
| [`hub-docker/get-tag`](../models/hub-docker/get-tag.md) | Resolve a tag such as `latest` to its digests and supported architectures, or check when a specific tag was last pushed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Fget-tag#inspect) |
| [`hub-docker/list-categories`](../models/hub-docker/list-categories.md) | Look up the category slug to filter a search by, or show the available categories. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Flist-categories#inspect) |
| [`hub-docker/list-namespace-repositories`](../models/hub-docker/list-namespace-repositories.md) | List public repositories for a Docker Hub namespace. Retrieve metadata, pull counts, star metrics, media types, and storage statistics by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Flist-namespace-repositories#inspect) |
| [`hub-docker/list-tags`](../models/hub-docker/list-tags.md) | List or filter the tags of an image, see which architectures each tag supports and when it was last pushed, and pick a tag or digest for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Flist-tags#inspect) |
| [`hub-docker/search-images`](../models/hub-docker/search-images.md) | Find container images by name or words before reading a repository or its tags; filter to official images, a CPU architecture or a category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hub-docker%2Fsearch-images#inspect) |

## Quick start

[Preview `hub-docker/get-image-vulnerability-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hub-docker%2Fget-image-vulnerability-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hub-docker/get-image-vulnerability-summary", "digests": ["sha256:e688fed0b0c7513a63364959e7d389c37ac8ecac7a6c6a31455eca2f5a71ab8b"], "repository": "nginx"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
