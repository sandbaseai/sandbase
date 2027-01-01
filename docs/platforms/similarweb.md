# Similarweb API: 7 endpoints with pricing and code examples

Call 7 Similarweb endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`similarweb/marketing-channel-share`](../models/similarweb/marketing-channel-share.md) | Get the share of a website's visits from each marketing channel (direct, search, social, referrals, mail, display) for one month. | [variable (reference: $0.5)](https://sandbaseai.github.io/cli/?model=similarweb%2Fmarketing-channel-share#inspect) |
| [`similarweb/outgoing-referrals`](../models/similarweb/outgoing-referrals.md) | Get the websites a site's visitors go to next, with visits, share and change for each destination. | [variable (reference: $0.3)](https://sandbaseai.github.io/cli/?model=similarweb%2Foutgoing-referrals#inspect) |
| [`similarweb/ppc-spend`](../models/similarweb/ppc-spend.md) | Get a website's estimated monthly paid-search (PPC) ad spend in USD. | [variable (reference: $0.075)](https://sandbaseai.github.io/cli/?model=similarweb%2Fppc-spend#inspect) |
| [`similarweb/referrals`](../models/similarweb/referrals.md) | Get the websites a site's referral traffic comes from, with visits, share and change for each referrer. | [variable (reference: $0.3)](https://sandbaseai.github.io/cli/?model=similarweb%2Freferrals#inspect) |
| [`similarweb/search`](../models/similarweb/search.md) | Look up estimated traffic metrics, engagement rates, and category rankings for a target domain. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=similarweb%2Fsearch#inspect) |
| [`similarweb/traffic-engagement`](../models/similarweb/traffic-engagement.md) | Get a website's traffic and engagement metrics month by month: visits, page views, visit duration, bounce rate and more. | [variable (reference: $0.075)](https://sandbaseai.github.io/cli/?model=similarweb%2Ftraffic-engagement#inspect) |
| [`similarweb/website-top-geographies`](../models/similarweb/website-top-geographies.md) | Get the countries a website's traffic comes from, with share and visits for each country. | [variable (reference: $0.225)](https://sandbaseai.github.io/cli/?model=similarweb%2Fwebsite-top-geographies#inspect) |

## Quick start

[Preview `similarweb/marketing-channel-share` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=similarweb%2Fmarketing-channel-share) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "similarweb/marketing-channel-share", "domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "limit": 5}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
