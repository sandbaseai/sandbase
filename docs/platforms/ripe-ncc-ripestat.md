# RIPE NCC / RIPEstat API: 4 endpoints with pricing and code examples

Call 4 RIPE NCC / RIPEstat endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ripe/get-asn-overview`](../models/ripe/get-asn-overview.md) | When you have an ASN (such as 'AS3333' or '3333') and want its holder organization, announcement status, and IANA assignment block. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ripe%2Fget-asn-overview#inspect) |
| [`ripe/get-country-stats`](../models/ripe/get-country-stats.md) | When you want the latest routed IPv4/IPv6 prefix counts and ASN counts for an ISO 3166-1 alpha-2 country code. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ripe%2Fget-country-stats#inspect) |
| [`ripe/list-announced-prefixes`](../models/ripe/list-announced-prefixes.md) | When you want the list of BGP-announced IPv4/IPv6 prefixes originated by an ASN. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ripe%2Flist-announced-prefixes#inspect) |
| [`ripe/lookup-ip`](../models/ripe/lookup-ip.md) | When you have an IP address or CIDR prefix and want its BGP announcement status, originating ASN(s), holder organization, and IANA… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ripe%2Flookup-ip#inspect) |

## Quick start

[Preview `ripe/get-asn-overview` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ripe%2Fget-asn-overview) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ripe/get-asn-overview", "asn": "3333"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
