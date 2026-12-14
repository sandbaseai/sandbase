# Georgia Secretary of State API: 6 endpoints with pricing and code examples

Call 6 Georgia Secretary of State endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`georgia-sos/get-business`](../models/georgia-sos/get-business.md) | After search_businesses, with the business_id of a row, for the full registry record of one entity. | about $0.01 per call |
| [`georgia-sos/get-filing-history`](../models/georgia-sos/get-filing-history.md) | With a business_id from search_businesses, to list an entity's filings and annual registrations. | about $0.01 per call |
| [`georgia-sos/get-name-history`](../models/georgia-sos/get-name-history.md) | With a business_id from search_businesses, to see the entity's former names. | about $0.01 per call |
| [`georgia-sos/search-businesses`](../models/georgia-sos/search-businesses.md) | Start here to find an entity's business_id and control number; use `get_business` for the full record. | about $0.01 per call |
| [`georgia-sos/search-service-of-process`](../models/georgia-sos/search-service-of-process.md) | To find lawsuits served on the Secretary of State as agent for a Georgia entity, by defendant or plaintiff name. | about $0.01 per call |
| [`georgia-sos/search-trademarks`](../models/georgia-sos/search-trademarks.md) | To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/get-business", "business_id": "567669"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
