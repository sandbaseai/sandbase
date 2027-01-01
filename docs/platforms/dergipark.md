# DergiPark API: 3 endpoints with pricing and code examples

Call 3 DergiPark endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dergipark-org-tr/get-record`](../models/dergipark-org-tr/get-record.md) | Fetching title, multilingual abstracts, authors, DOI, and journal source for a specific DergiPark article. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dergipark-org-tr%2Fget-record#inspect) |
| [`dergipark-org-tr/list-records`](../models/dergipark-org-tr/list-records.md) | Listing Turkish academic journal articles by date range or journal set with OAI-PMH resumptionToken pagination. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dergipark-org-tr%2Flist-records#inspect) |
| [`dergipark-org-tr/list-sets`](../models/dergipark-org-tr/list-sets.md) | Discovering DergiPark journal setSpec codes (such as mulkiye, adyumbd) to filter list_records. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=dergipark-org-tr%2Flist-sets#inspect) |

## Quick start

[Preview `dergipark-org-tr/get-record` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dergipark-org-tr%2Fget-record) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dergipark-org-tr/get-record", "identifier": "oai:dergipark.org.tr:record/1892195"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
