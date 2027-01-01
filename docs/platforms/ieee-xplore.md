# IEEE Xplore API: 7 endpoints with pricing and code examples

Call 7 IEEE Xplore endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ieeexplore-ieee/get-article`](../models/ieeexplore-ieee/get-article.md) | One known document. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Fget-article#inspect) |
| [`ieeexplore-ieee/get-article-citations`](../models/ieeexplore-ieee/get-article-citations.md) | Forward citations of a known article number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Fget-article-citations#inspect) |
| [`ieeexplore-ieee/get-article-references`](../models/ieeexplore-ieee/get-article-references.md) | Bibliography of a known article number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Fget-article-references#inspect) |
| [`ieeexplore-ieee/get-author`](../models/ieeexplore-ieee/get-author.md) | One author id from search_articles or get_article authors[].author_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Fget-author#inspect) |
| [`ieeexplore-ieee/get-publication`](../models/ieeexplore-ieee/get-publication.md) | A publication_number from a search record or get_article. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Fget-publication#inspect) |
| [`ieeexplore-ieee/list-issue-articles`](../models/ieeexplore-ieee/list-issue-articles.md) | Browse everything published in an issue / proceedings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Flist-issue-articles#inspect) |
| [`ieeexplore-ieee/search-articles`](../models/ieeexplore-ieee/search-articles.md) | Discovery: find documents on a topic, resolve a DOI to an article number, or list an author's publications. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ieeexplore-ieee%2Fsearch-articles#inspect) |

## Quick start

[Preview `ieeexplore-ieee/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ieeexplore-ieee%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ieeexplore-ieee/get-article", "article_number": "8036930"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
