# Contracts Finder API: 3 endpoints with pricing and code examples

Call 3 Contracts Finder endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`contractsfinder-service-gov-uk/get-notice`](../models/contractsfinder-service-gov-uk/get-notice.md) | Get UK procurement notice details, award values, buyer contacts, and document links using a notice ID, OCID, or Contracts Finder URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=contractsfinder-service-gov-uk%2Fget-notice#inspect) |
| [`contractsfinder-service-gov-uk/notices-by-date`](../models/contractsfinder-service-gov-uk/notices-by-date.md) | Use for 'what was published on Contracts Finder between X and Y' or to harvest the feed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=contractsfinder-service-gov-uk%2Fnotices-by-date#inspect) |
| [`contractsfinder-service-gov-uk/search-notices`](../models/contractsfinder-service-gov-uk/search-notices.md) | Search UK public sector procurement notices and awards by keyword, CPV code, region, or value. Get notice summaries, match counts, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=contractsfinder-service-gov-uk%2Fsearch-notices#inspect) |

## Quick start

[Preview `contractsfinder-service-gov-uk/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=contractsfinder-service-gov-uk%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "contractsfinder-service-gov-uk/get-notice", "notice_id": "d31a962c-38c5-4a90-bf3c-7c045a2f5c6c"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
