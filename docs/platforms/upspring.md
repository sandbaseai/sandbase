# Upspring API: 14 endpoints with pricing and code examples

Call 14 Upspring endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`upspring/ads-breakdown`](../models/upspring/ads-breakdown.md) | Use for how a market advertises: the share of hooks, personas, offers or formats across a vertical, brand or filter. | about $0.05 per call |
| [`upspring/ads-browse`](../models/upspring/ads-browse.md) | Use to list a brand's or a vertical's ads by filter: what an advertiser is running now (advertiser_id + is_active=true), the winners in a… | about $0.05 per call |
| [`upspring/ads-detail`](../models/upspring/ads-detail.md) | Use for everything about one ad: its scored creative dimensions, hook, offer, landing page URL and product data. | about $0.1 per call |
| [`upspring/ads-landing-page`](../models/upspring/ads-landing-page.md) | Use for one landing page in full, with comparable pages from other brands. | about $0.1 per call |
| [`upspring/ads-landing-pages`](../models/upspring/ads-landing-pages.md) | Use to find the landing pages brands return their Meta ads to, by type, market or language. | about $0.05 per call |
| [`upspring/ads-search`](../models/upspring/ads-search.md) | Use to find Meta ads matching a free-text idea, relevance-ranked across Upspring's competitor ad corpus, optionally in given countries. | about $0.05 per call |
| [`upspring/ads-similar`](../models/upspring/ads-similar.md) | Use to find ads creatively like one ad, from the same brand and from its competitors. | about $0.05 per call |
| [`upspring/advertisers-brief`](../models/upspring/advertisers-brief.md) | Use for a brand's ad strategy at a glance: size grades, Facebook and Instagram followers, Reddit sentiment, its creative fingerprint… | about $0.1 per call |
| [`upspring/advertisers-by-domain`](../models/upspring/advertisers-by-domain.md) | Use when all you have is a company's website: resolves it to one advertiser and returns the same brief as advertisers/brief, including its… | about $0.1 per call |
| [`upspring/advertisers-request`](../models/upspring/advertisers-request.md) | Use when advertisers/brief answers not found or status unavailable for an advertiser id you know exists: asks Upspring to source it, then… | about $0.001 per call |
| [`upspring/advertisers-search`](../models/upspring/advertisers-search.md) | Use to find a brand's advertiser id by name, website or Facebook page, or to list and rank the advertisers in a vertical, category or… | about $0.05 per call |
| [`upspring/advertisers-similar`](../models/upspring/advertisers-similar.md) | Use for lookalike advertisers in one country: a brand's direct competitors (match_on=competitors), or brands built like it in any industry… | about $0.05 per call |
| [`upspring/taxonomy-vertical`](../models/upspring/taxonomy-vertical.md) | Use, free, before filtering ads by persona, hook or another dimension: lists the valid ids in one vertical. | about $0.001 per call |
| [`upspring/taxonomy-verticals`](../models/upspring/taxonomy-verticals.md) | Use first, free, to learn the vertical and category ids the ads and advertiser filters accept. | about $0.001 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/ads-breakdown", "group_by": "media_type"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
