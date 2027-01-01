# IPinfo API: 3 endpoints with pricing and code examples

Call 3 IPinfo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ipinfo/get-asn`](../models/ipinfo/get-asn.md) | Look up metadata and announced IP prefix ranges for any Autonomous System Number by providing an ASN identifier and an optional prefix… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ipinfo%2Fget-asn#inspect) |
| [`ipinfo/list-countries`](../models/ipinfo/list-countries.md) | Browsing or searching country-level IP space pages on ipinfo.io. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ipinfo%2Flist-countries#inspect) |
| [`ipinfo/lookup-ip`](../models/ipinfo/lookup-ip.md) | Enriching an IPv4 or IPv6 address with geographic location and network ownership. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ipinfo%2Flookup-ip#inspect) |

## Quick start

[Preview `ipinfo/get-asn` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ipinfo%2Fget-asn) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ipinfo/get-asn", "asn": "AS15169"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
