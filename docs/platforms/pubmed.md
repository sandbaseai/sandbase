# PubMed API: 6 endpoints with pricing and code examples

Call 6 PubMed endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pubmed/article`](../models/pubmed/article.md) | After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one article. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubmed%2Farticle#inspect) |
| [`pubmed/full-text`](../models/pubmed/full-text.md) | Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article` identifiers or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubmed%2Ffull-text#inspect) |
| [`pubmed/related`](../models/pubmed/related.md) | Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it (`cited_in`) or what it built… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubmed%2Frelated#inspect) |
| [`pubmed/resolve-ids`](../models/pubmed/resolve-ids.md) | Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubmed%2Fresolve-ids#inspect) |
| [`pubmed/search`](../models/pubmed/search.md) | Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the abstract and MeSH terms,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubmed%2Fsearch#inspect) |
| [`pubmed/summaries`](../models/pubmed/summaries.md) | Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved with `resolve_ids`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubmed%2Fsummaries#inspect) |

## Quick start

[Preview `pubmed/article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pubmed%2Farticle) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/article", "pmid": "37742320"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
