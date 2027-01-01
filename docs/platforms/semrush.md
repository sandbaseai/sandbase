# Semrush API: 19 endpoints with pricing and code examples

Call 19 Semrush endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Semrush in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Semrush%22) · Add keywords or filter by type and price. No API key required.

[View 2 endpoints with a shared daily allowance](../browse/free-quota.md#quota-semrush) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`semrush/backlink-anchors`](../models/semrush/backlink-anchors.md) | Anchor texts used in backlinks to a domain or URL, with backlink counts per anchor. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Fbacklink-anchors#inspect) |
| [`semrush/backlink-competitors`](../models/semrush/backlink-competitors.md) | Domains with a backlink profile similar to the target, ranked by similarity. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Fbacklink-competitors#inspect) |
| [`semrush/backlinks`](../models/semrush/backlinks.md) | Backlinks pointing to a domain or URL, with source URL, target URL and anchor text. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Fbacklinks#inspect) |
| [`semrush/backlinks-overview`](../models/semrush/backlinks-overview.md) | Backlink summary for a domain or URL: Authority Score, total backlinks, referring domains, URLs and IPs. | [$0.004 per call](https://sandbaseai.github.io/cli/?model=semrush%2Fbacklinks-overview#inspect) |
| [`semrush/broad-match-keywords`](../models/semrush/broad-match-keywords.md) | Broad-match keyword ideas for a seed phrase with search volume, CPC and competition, from a regional database. | [variable (reference: $0.04)](https://sandbaseai.github.io/cli/?model=semrush%2Fbroad-match-keywords#inspect) |
| [`semrush/domain-organic-competitors`](../models/semrush/domain-organic-competitors.md) | Domains competing with the target in Google organic results, with relevance and common keywords. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-organic-competitors#inspect) |
| [`semrush/domain-organic-keywords`](../models/semrush/domain-organic-keywords.md) | Keywords a domain ranks for in Google organic search, with position, search volume, CPC and URL. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-organic-keywords#inspect) |
| [`semrush/domain-overview`](../models/semrush/domain-overview.md) | Semrush rank, organic keywords, organic traffic, traffic cost and paid keywords for a domain. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-overview#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=semrush%2Fdomain-overview) |
| [`semrush/domain-paid-keywords`](../models/semrush/domain-paid-keywords.md) | Keywords a domain bids on in Google Ads, with ad position, search volume, CPC and landing URL. | [variable (reference: $0.04)](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-paid-keywords#inspect) |
| [`semrush/domain-rank-history`](../models/semrush/domain-rank-history.md) | Monthly history of a domain's Semrush rank, organic keywords, organic traffic and traffic cost. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-rank-history#inspect) |
| [`semrush/domain-vs-domain`](../models/semrush/domain-vs-domain.md) | Keyword gap between domains: shared and unique keywords with each domain's ranking position. | [variable (reference: $0.16)](https://sandbaseai.github.io/cli/?model=semrush%2Fdomain-vs-domain#inspect) |
| [`semrush/indexed-pages`](../models/semrush/indexed-pages.md) | Pages of a domain that receive backlinks, with the backlink count of each page. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Findexed-pages#inspect) |
| [`semrush/keyword-difficulty`](../models/semrush/keyword-difficulty.md) | Keyword difficulty score (0-100) for a phrase in a regional Semrush database. | [variable (reference: $0.005)](https://sandbaseai.github.io/cli/?model=semrush%2Fkeyword-difficulty#inspect) |
| [`semrush/keyword-organic-results`](../models/semrush/keyword-organic-results.md) | Domains and URLs ranking in Google organic results for a keyword, by position. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=semrush%2Fkeyword-organic-results#inspect) |
| [`semrush/keyword-overview`](../models/semrush/keyword-overview.md) | Search volume, CPC, competition and number of results for a keyword in a regional database. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=semrush%2Fkeyword-overview#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=semrush%2Fkeyword-overview) |
| [`semrush/keyword-paid-results`](../models/semrush/keyword-paid-results.md) | Advertisers bidding on a keyword in Google Ads, with ad position and landing URL. | [variable (reference: $0.04)](https://sandbaseai.github.io/cli/?model=semrush%2Fkeyword-paid-results#inspect) |
| [`semrush/question-keywords`](../models/semrush/question-keywords.md) | Question-form keyword ideas for a seed phrase, with search volume, CPC and competition. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Fquestion-keywords#inspect) |
| [`semrush/referring-domains`](../models/semrush/referring-domains.md) | Domains linking to the target, with the number of backlinks from each domain. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=semrush%2Freferring-domains#inspect) |
| [`semrush/url-organic-keywords`](../models/semrush/url-organic-keywords.md) | Keywords a single URL ranks for in Google organic search, with position, search volume and CPC. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=semrush%2Furl-organic-keywords#inspect) |

## Quick start

[Preview `semrush/backlink-anchors` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=semrush%2Fbacklink-anchors) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "semrush/backlink-anchors", "target": "nike.com", "target_type": "root_domain"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
