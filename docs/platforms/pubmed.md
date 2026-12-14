# PubMed API: 6 endpoints with pricing and code examples

Call 6 PubMed endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`pubmed/article`](../models/pubmed/article.md) | After `search` or `resolve_ids`, to read the abstract, MeSH indexing, affiliations, funding or references of one article. | about $0.01 per call |
| [`pubmed/full-text`](../models/pubmed/full-text.md) | Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article` identifiers or… | about $0.01 per call |
| [`pubmed/related`](../models/pubmed/related.md) | Expand from one paper to its neighbourhood: reviews on the same topic (`similar`), later work building on it (`cited_in`) or what it built… | about $0.01 per call |
| [`pubmed/resolve-ids`](../models/pubmed/resolve-ids.md) | Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`. | about $0.01 per call |
| [`pubmed/search`](../models/pubmed/search.md) | Start here to find PMIDs (or PMCIDs with `db=pmc`) for a topic, author or journal; then call `article` for the abstract and MeSH terms,… | about $0.01 per call |
| [`pubmed/summaries`](../models/pubmed/summaries.md) | Batch lookup of bibliographic metadata for known ids (from `search`, `related`, a reference list or a DOI resolved with `resolve_ids`). | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/article"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
