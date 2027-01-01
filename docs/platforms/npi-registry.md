# NPI Registry API: 3 endpoints with pricing and code examples

Call 3 NPI Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`npiregistry-cms-hhs/locations`](../models/npiregistry-cms-hhs/locations.md) | Practice locations for one 10-digit NPI: the primary practice location plus every secondary practice location NPPES lists, with phone/fax,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=npiregistry-cms-hhs%2Flocations#inspect) |
| [`npiregistry-cms-hhs/provider`](../models/npiregistry-cms-hhs/provider.md) | Full NPPES record for one 10-digit NPI: entity type, name, credential, status, enumeration and change dates, all taxonomies (specialties)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=npiregistry-cms-hhs%2Fprovider#inspect) |
| [`npiregistry-cms-hhs/search`](../models/npiregistry-cms-hhs/search.md) | Search the CMS NPPES NPI Registry for healthcare providers (individuals or organizations) by name, organization, taxonomy/specialty, city,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=npiregistry-cms-hhs%2Fsearch#inspect) |

## Quick start

[Preview `npiregistry-cms-hhs/locations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=npiregistry-cms-hhs%2Flocations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npiregistry-cms-hhs/locations", "npi": "1902858152"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
