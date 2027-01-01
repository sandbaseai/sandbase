# Zillow API: 7 endpoints with pricing and code examples

Call 7 Zillow endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 2 endpoints with a shared daily allowance](../browse/free-quota.md#quota-zillow) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zillow/agent-profile`](../models/zillow/agent-profile.md) | Fetch one Zillow real estate agent's profile by URL: name, phone, email, brokerage, rating, review count, sales, and service areas. | [$0.0008 per call](https://sandbaseai.github.io/cli/?model=zillow%2Fagent-profile#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=zillow%2Fagent-profile) |
| [`zillow/agents`](../models/zillow/agents.md) | Search real estate agents on Zillow by state abbreviation, with optional filters for city, brokerage, and rating. Returns agent profiles,… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=zillow%2Fagents#inspect) |
| [`zillow/mortgage-rates`](../models/zillow/mortgage-rates.md) | Retrieve current mortgage interest rates from Zillow Home Loans. Returns rates for various loan types including conventional fixed… | [$0.05 per call](https://sandbaseai.github.io/cli/?model=zillow%2Fmortgage-rates#inspect) |
| [`zillow/open-houses`](../models/zillow/open-houses.md) | Retrieve the scheduled open houses for a property listing by its Zillow property ID (zpid), together with the property's address for… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=zillow%2Fopen-houses#inspect) |
| [`zillow/property-details`](../models/zillow/property-details.md) | Fetch full details for a single Zillow property listing by URL (price, facts and features, photos, and price/tax history). | [$0.0008 per call](https://sandbaseai.github.io/cli/?model=zillow%2Fproperty-details#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=zillow%2Fproperty-details) |
| [`zillow/search`](../models/zillow/search.md) | Search Zillow listings by region or map bounds with status, price, beds, baths, home type and size filters, returning address, price,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=zillow%2Fsearch#inspect) |
| [`zillow/zestimate`](../models/zillow/zestimate.md) | Get a home's Zestimate and rent Zestimate from Zillow by its listing URL, along with price, facts and features, photos, and price/tax… | [variable (reference: $0.0008)](https://sandbaseai.github.io/cli/?model=zillow%2Fzestimate#inspect) |

## Quick start

[Preview `zillow/agent-profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zillow%2Fagent-profile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zillow/agent-profile", "url": "https://www.zillow.com/profile/gregorycarlsonATX/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
