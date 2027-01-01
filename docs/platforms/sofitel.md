# Sofitel API: 8 endpoints with pricing and code examples

Call 8 Sofitel endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sofitel-accor/hotel`](../models/sofitel-accor/hotel.md) | After list_hotels. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotel#inspect) |
| [`sofitel-accor/hotel-availability-calendar`](../models/sofitel-accor/hotel-availability-calendar.md) | To find open dates before calling hotel_prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotel-availability-calendar#inspect) |
| [`sofitel-accor/hotel-meeting-rooms`](../models/sofitel-accor/hotel-meeting-rooms.md) | For banquet or conference capacity questions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotel-meeting-rooms#inspect) |
| [`sofitel-accor/hotel-prices`](../models/sofitel-accor/hotel-prices.md) | For a price on given dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotel-prices#inspect) |
| [`sofitel-accor/hotel-restaurant`](../models/sofitel-accor/hotel-restaurant.md) | With an outlet code from hotel (R00n restaurants, B00n bars). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotel-restaurant#inspect) |
| [`sofitel-accor/hotel-rooms`](../models/sofitel-accor/hotel-rooms.md) | For room names and codes (the codes match hotel_prices offers). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotel-rooms#inspect) |
| [`sofitel-accor/hotels-best-offers`](../models/sofitel-accor/hotels-best-offers.md) | To compare several Sofitel hotels for the same dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Fhotels-best-offers#inspect) |
| [`sofitel-accor/list-hotels`](../models/sofitel-accor/list-hotels.md) | Start here to find a hotel's rid; every other function needs it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sofitel-accor%2Flist-hotels#inspect) |

## Quick start

[Preview `sofitel-accor/hotel` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sofitel-accor%2Fhotel) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sofitel-accor/hotel", "rid": "1295"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
