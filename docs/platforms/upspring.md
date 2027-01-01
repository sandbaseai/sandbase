# Upspring API: 14 endpoints with pricing and code examples

Call 14 Upspring endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`upspring/ads-breakdown`](../models/upspring/ads-breakdown.md) | Use for how a market advertises: the share of hooks, personas, offers or formats across a vertical, brand or filter. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-breakdown#inspect) |
| [`upspring/ads-browse`](../models/upspring/ads-browse.md) | Use to list a brand's or a vertical's ads by filter: what an advertiser is running now (advertiser_id + is_active=true), the winners in a… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-browse#inspect) |
| [`upspring/ads-detail`](../models/upspring/ads-detail.md) | Use for everything about one ad: its scored creative dimensions, hook, offer, landing page URL and product data. | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-detail#inspect) |
| [`upspring/ads-landing-page`](../models/upspring/ads-landing-page.md) | Use for one landing page in full, with comparable pages from other brands. | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-landing-page#inspect) |
| [`upspring/ads-landing-pages`](../models/upspring/ads-landing-pages.md) | Use to find the landing pages brands return their Meta ads to, by type, market or language. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-landing-pages#inspect) |
| [`upspring/ads-search`](../models/upspring/ads-search.md) | Use to find Meta ads matching a free-text idea, relevance-ranked across Upspring's competitor ad corpus, optionally in given countries. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-search#inspect) |
| [`upspring/ads-similar`](../models/upspring/ads-similar.md) | Use to find ads creatively like one ad, from the same brand and from its competitors. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fads-similar#inspect) |
| [`upspring/advertisers-brief`](../models/upspring/advertisers-brief.md) | Use for a brand's ad strategy at a glance: size grades, Facebook and Instagram followers, Reddit sentiment, its creative fingerprint… | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-brief#inspect) |
| [`upspring/advertisers-by-domain`](../models/upspring/advertisers-by-domain.md) | Use when all you have is a company's website: resolves it to one advertiser and returns the same brief as advertisers/brief, including its… | [variable (reference: $0.1)](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-by-domain#inspect) |
| [`upspring/advertisers-request`](../models/upspring/advertisers-request.md) | Use when advertisers/brief answers not found or status unavailable for an advertiser id you know exists: asks Upspring to source it, then… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-request#inspect) |
| [`upspring/advertisers-search`](../models/upspring/advertisers-search.md) | Use to find a brand's advertiser id by name, website or Facebook page, or to list and rank the advertisers in a vertical, category or… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-search#inspect) |
| [`upspring/advertisers-similar`](../models/upspring/advertisers-similar.md) | Use for lookalike advertisers in one country: a brand's direct competitors (match_on=competitors), or brands built like it in any industry… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=upspring%2Fadvertisers-similar#inspect) |
| [`upspring/taxonomy-vertical`](../models/upspring/taxonomy-vertical.md) | Use, free, before filtering ads by persona, hook or another dimension: lists the valid ids in one vertical. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=upspring%2Ftaxonomy-vertical#inspect) |
| [`upspring/taxonomy-verticals`](../models/upspring/taxonomy-verticals.md) | Use first, free, to learn the vertical and category ids the ads and advertiser filters accept. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=upspring%2Ftaxonomy-verticals#inspect) |

## Quick start

[Preview `upspring/ads-breakdown` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=upspring%2Fads-breakdown) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-breakdown", "group_by": "media_type"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
