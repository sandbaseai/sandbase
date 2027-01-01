# Ahrefs API: 38 endpoints with pricing and code examples

Call 38 Ahrefs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Ahrefs in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Ahrefs%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`ahrefs/batch-analysis-batch-analysis`](../models/ahrefs/batch-analysis-batch-analysis.md) | Get Domain Rating, backlinks, and traffic metrics for up to 100 targets at once. | variable (reference: $0.013545) |
| [`ahrefs/domain-rating`](../models/ahrefs/domain-rating.md) | Return the Ahrefs Domain Rating (0-100 authority score) and Ahrefs Rank for a target domain on a given date. 4xx/5xx are not charged. | $0.08 per call |
| [`ahrefs/keywords-explorer-matching-terms`](../models/ahrefs/keywords-explorer-matching-terms.md) | Find keyword ideas containing seed terms, with volume and difficulty. | variable (reference: $0.01419) |
| [`ahrefs/keywords-explorer-overview`](../models/ahrefs/keywords-explorer-overview.md) | Get volume, difficulty, traffic potential, intent, and CPC for up to 100 keywords. | variable (reference: $0.02709) |
| [`ahrefs/keywords-explorer-related-terms`](../models/ahrefs/keywords-explorer-related-terms.md) | Find keywords related to seed terms, with volume and difficulty. | variable (reference: $0.01419) |
| [`ahrefs/keywords-explorer-search-suggestions`](../models/ahrefs/keywords-explorer-search-suggestions.md) | Get autocomplete-style keyword suggestions for seeds, with volume and CPC. | variable (reference: $0.00774) |
| [`ahrefs/keywords-explorer-volume-by-country`](../models/ahrefs/keywords-explorer-volume-by-country.md) | Split a keyword's search volume across countries. | variable (reference: $0.007095) |
| [`ahrefs/keywords-explorer-volume-history`](../models/ahrefs/keywords-explorer-volume-history.md) | Track a keyword's monthly search volume over time in one country. | variable (reference: $0.00129) |
| [`ahrefs/metrics`](../models/ahrefs/metrics.md) | Return core Site Explorer metrics for a target domain on a given date: organic and paid keyword counts, top-3 keyword count, organic… | $0.08 per call |
| [`ahrefs/serp-overview-serp-overview`](../models/ahrefs/serp-overview-serp-overview.md) | Get the top organic results for a keyword with ratings, backlinks, and traffic. | variable (reference: $0.0129) |
| [`ahrefs/site-explorer-ai-responses-count`](../models/ahrefs/site-explorer-ai-responses-count.md) | Count how often eight AI assistants cite a target in generated answers. | variable (reference: $0.087075) |
| [`ahrefs/site-explorer-all-backlinks`](../models/ahrefs/site-explorer-all-backlinks.md) | List a target's backlinks with anchors, source ratings, and link attributes. | variable (reference: $0.00645) |
| [`ahrefs/site-explorer-anchors`](../models/ahrefs/site-explorer-anchors.md) | Break down a target's backlinks by anchor text with referring-domain counts. | variable (reference: $0.005805) |
| [`ahrefs/site-explorer-backlinks-stats`](../models/ahrefs/site-explorer-backlinks-stats.md) | Get a target's live and all-time backlink and referring-domain totals. | variable (reference: $0.00774) |
| [`ahrefs/site-explorer-broken-backlinks`](../models/ahrefs/site-explorer-broken-backlinks.md) | List backlinks pointing at a target's broken (non-200) pages. | variable (reference: $0.005805) |
| [`ahrefs/site-explorer-crawled-pages`](../models/ahrefs/site-explorer-crawled-pages.md) | List a target's pages known to the crawler with URL Rating and HTTP codes. | variable (reference: $0.00645) |
| [`ahrefs/site-explorer-domain-rating`](../models/ahrefs/site-explorer-domain-rating.md) | Get a target's Domain Rating (0-100 link authority) and its global rank. | variable (reference: $0.00129) |
| [`ahrefs/site-explorer-domain-rating-history`](../models/ahrefs/site-explorer-domain-rating-history.md) | Track a target's Domain Rating over time, one row per date bucket. | variable (reference: $0.00129) |
| [`ahrefs/site-explorer-keywords-history`](../models/ahrefs/site-explorer-keywords-history.md) | Track a target's ranking keyword counts by position bucket over time. | variable (reference: $0.00387) |
| [`ahrefs/site-explorer-linked-anchors-external`](../models/ahrefs/site-explorer-linked-anchors-external.md) | Break down a target's outbound external links by anchor text. | variable (reference: $0.003225) |
| [`ahrefs/site-explorer-linked-anchors-internal`](../models/ahrefs/site-explorer-linked-anchors-internal.md) | Break down a target's internal links by anchor text. | variable (reference: $0.00258) |
| [`ahrefs/site-explorer-linkeddomains`](../models/ahrefs/site-explorer-linkeddomains.md) | List domains a target links out to, with link and page counts. | variable (reference: $0.00258) |
| [`ahrefs/site-explorer-metrics`](../models/ahrefs/site-explorer-metrics.md) | Get a target's organic and paid keywords, traffic, and cost estimates. | variable (reference: $0.02838) |
| [`ahrefs/site-explorer-metrics-by-country`](../models/ahrefs/site-explorer-metrics-by-country.md) | Split a target's organic and paid keywords and traffic by country. | variable (reference: $0.014835) |
| [`ahrefs/site-explorer-metrics-history`](../models/ahrefs/site-explorer-metrics-history.md) | Track a target's organic and paid traffic estimates over time. | variable (reference: $0.013545) |
| [`ahrefs/site-explorer-organic-competitors`](../models/ahrefs/site-explorer-organic-competitors.md) | Find domains competing with a target in organic search, with keyword overlap. | variable (reference: $0.00903) |
| [`ahrefs/site-explorer-organic-keywords`](../models/ahrefs/site-explorer-organic-keywords.md) | List keywords a target ranks for with position, volume, and traffic estimates. | variable (reference: $0.01548) |
| [`ahrefs/site-explorer-outlinks-stats`](../models/ahrefs/site-explorer-outlinks-stats.md) | Get a target's outbound link totals: external, internal, and dofollow counts. | variable (reference: $0.00258) |
| [`ahrefs/site-explorer-pages-by-backlinks`](../models/ahrefs/site-explorer-pages-by-backlinks.md) | List a target's pages ordered by backlink and referring-domain counts. | variable (reference: $0.00516) |
| [`ahrefs/site-explorer-pages-by-internal-links`](../models/ahrefs/site-explorer-pages-by-internal-links.md) | List a target's pages ordered by incoming internal link counts. | variable (reference: $0.001935) |
| [`ahrefs/site-explorer-pages-by-traffic`](../models/ahrefs/site-explorer-pages-by-traffic.md) | Bucket a target's pages into organic-traffic ranges with totals per range. | variable (reference: $0.03612) |
| [`ahrefs/site-explorer-pages-history`](../models/ahrefs/site-explorer-pages-history.md) | Track how many of a target's pages rank in organic search over time. | variable (reference: $0.00129) |
| [`ahrefs/site-explorer-paid-pages`](../models/ahrefs/site-explorer-paid-pages.md) | List a target's paid-search landing pages with traffic and ad counts. | variable (reference: $0.008385) |
| [`ahrefs/site-explorer-refdomains`](../models/ahrefs/site-explorer-refdomains.md) | List domains linking to a target with Domain Rating and link counts. | variable (reference: $0.00387) |
| [`ahrefs/site-explorer-refdomains-history`](../models/ahrefs/site-explorer-refdomains-history.md) | Track a target's referring-domain count over time. | variable (reference: $0.00387) |
| [`ahrefs/site-explorer-top-pages`](../models/ahrefs/site-explorer-top-pages.md) | List a target's pages by estimated organic traffic and top keyword. | variable (reference: $0.014835) |
| [`ahrefs/site-explorer-total-search-volume-history`](../models/ahrefs/site-explorer-total-search-volume-history.md) | Track total search volume of keywords a target ranks for over time. | variable (reference: $0.007095) |
| [`ahrefs/site-explorer-url-rating-history`](../models/ahrefs/site-explorer-url-rating-history.md) | Track a target URL's rating over time, one row per date bucket. | variable (reference: $0.00129) |

## Quick start

[Preview `ahrefs/batch-analysis-batch-analysis` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ahrefs%2Fbatch-analysis-batch-analysis) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ahrefs/batch-analysis-batch-analysis", "targets": [{"url": "ahrefs.com"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
