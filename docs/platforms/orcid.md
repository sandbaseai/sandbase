# ORCID API: 3 endpoints with pricing and code examples

Call 3 ORCID endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`orcid/get-profile`](../models/orcid/get-profile.md) | Inspect a researcher's public bio, affiliations, and profile metadata by ORCID iD. | variable (reference: $0.01) |
| [`orcid/get-works`](../models/orcid/get-works.md) | Retrieve the bibliography of publications and outputs linked to an ORCID iD. | variable (reference: $0.01) |
| [`orcid/search-researchers`](../models/orcid/search-researchers.md) | Find researchers and their ORCID iDs by name, institution, or topic. | variable (reference: $0.01) |

## Quick start

[Preview `orcid/get-profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=orcid%2Fget-profile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "orcid/get-profile", "orcid": "0000-0002-1825-0097"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
