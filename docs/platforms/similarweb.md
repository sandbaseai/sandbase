# Similarweb API: 6 endpoints with pricing and code examples

Call 6 Similarweb endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`similarweb/marketing-channel-share`](../models/similarweb/marketing-channel-share.md) | Get the share of a website's visits from each marketing channel (direct, search, social, referrals, mail, display) for one month. | about $0.5 per call |
| [`similarweb/outgoing-referrals`](../models/similarweb/outgoing-referrals.md) | Get the websites a site's visitors go to next, with visits, share and change for each destination. | about $0.3 per call |
| [`similarweb/ppc-spend`](../models/similarweb/ppc-spend.md) | Get a website's estimated monthly paid-search (PPC) ad spend in USD. | about $0.075 per call |
| [`similarweb/referrals`](../models/similarweb/referrals.md) | Get the websites a site's referral traffic comes from, with visits, share and change for each referrer. | about $0.3 per call |
| [`similarweb/traffic-engagement`](../models/similarweb/traffic-engagement.md) | Get a website's traffic and engagement metrics month by month: visits, page views, visit duration, bounce rate and more. | about $0.075 per call |
| [`similarweb/website-top-geographies`](../models/similarweb/website-top-geographies.md) | Get the countries a website's traffic comes from, with share and visits for each country. | about $0.225 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "similarweb/marketing-channel-share", "domain": "cnn.com", "start_date": "2026-11", "end_date": "2026-11", "limit": 5}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
