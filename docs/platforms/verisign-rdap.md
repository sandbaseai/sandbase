# Verisign RDAP API: 4 endpoints with pricing and code examples

Call 4 Verisign RDAP endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rdap-verisign/check-registration-status`](../models/rdap-verisign/check-registration-status.md) | Screening several candidate .com/.net names for availability. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rdap-verisign%2Fcheck-registration-status#inspect) |
| [`rdap-verisign/domain-lookup`](../models/rdap-verisign/domain-lookup.md) | Start here for any question about one specific .com/.net/.cc/.name domain. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rdap-verisign%2Fdomain-lookup#inspect) |
| [`rdap-verisign/nameserver-lookup`](../models/rdap-verisign/nameserver-lookup.md) | Resolve the nameservers[] returned by domain_lookup to their registry glue addresses. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rdap-verisign%2Fnameserver-lookup#inspect) |
| [`rdap-verisign/registrar-lookup`](../models/rdap-verisign/registrar-lookup.md) | Follow registrar.iana_id from domain_lookup to the registrar's published contact details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rdap-verisign%2Fregistrar-lookup#inspect) |

## Quick start

[Preview `rdap-verisign/check-registration-status` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rdap-verisign%2Fcheck-registration-status) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rdap-verisign/check-registration-status", "domains": ["verisign.com"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
