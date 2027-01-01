# SynXis API: 4 endpoints with pricing and code examples

Call 4 SynXis endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`be-synxis/get-availability`](../models/be-synxis/get-availability.md) | The core question: what can I book at this hotel for these dates and how much does it cost. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=be-synxis%2Fget-availability#inspect) |
| [`be-synxis/get-hotel`](../models/be-synxis/get-hotel.md) | Property facts for a hotel id found in a booking URL or in list_chain_hotels. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=be-synxis%2Fget-hotel#inspect) |
| [`be-synxis/get-lead-rates`](../models/be-synxis/get-lead-rates.md) | Compare a chain's hotels for one stay before fetching full availability for one of them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=be-synxis%2Fget-lead-rates#inspect) |
| [`be-synxis/list-chain-hotels`](../models/be-synxis/list-chain-hotels.md) | Discover hotel ids for a chain before calling get_availability, get_lead_rates or get_hotel. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=be-synxis%2Flist-chain-hotels#inspect) |

## Quick start

[Preview `be-synxis/get-availability` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=be-synxis%2Fget-availability) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "be-synxis/get-availability", "url": "https://be.synxis.com/?chain=5154&hotel=45755&level=hotel&locale=en-US&arrive=2027-03-10&depart=2027-03-11&adult=2&child=0&rooms=1&currency=USD"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
