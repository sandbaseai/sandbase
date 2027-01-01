# MSC API: 8 endpoints with pricing and code examples

Call 8 MSC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`msc/eu-first-port-arrivals`](../models/msc/eu-first-port-arrivals.md) | EU customs pre-arrival work: which MSC vessel/voyage enters the EU where and when, and the customs office code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Feu-first-port-arrivals#inspect) |
| [`msc/list-advisories`](../models/msc/list-advisories.md) | Surcharges, service changes, port congestion notices and rate announcements MSC has published; paginate with `page` while `next_page` is… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Flist-advisories#inspect) |
| [`msc/list-ports`](../models/msc/list-ports.md) | Before search_sailing_schedule or port_arrivals_departures when you have a port name and need its MSC port id or UN/LOCODE. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Flist-ports#inspect) |
| [`msc/list-vessels`](../models/msc/list-vessels.md) | Find the IMO number for vessel_schedule from a vessel name, or check that a vessel is in MSC's schedule system. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Flist-vessels#inspect) |
| [`msc/port-arrivals-departures`](../models/msc/port-arrivals-departures.md) | What MSC vessels are due at a port in the coming days; port codes come from list_ports or tracking events. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Fport-arrivals-departures#inspect) |
| [`msc/search-sailing-schedule`](../models/msc/search-sailing-schedule.md) | Planning a shipment: which MSC sailings connect two ports from a date, how long they take and when cargo must be at the terminal. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Fsearch-sailing-schedule#inspect) |
| [`msc/track-shipment`](../models/msc/track-shipment.md) | Any 'where is my container / B/L' question. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Ftrack-shipment#inspect) |
| [`msc/vessel-schedule`](../models/msc/vessel-schedule.md) | Where a vessel is and where it calls next; IMO numbers come from list_vessels, tracking events or sailing schedules. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msc%2Fvessel-schedule#inspect) |

## Quick start

[Preview `msc/eu-first-port-arrivals` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=msc%2Feu-first-port-arrivals) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "msc/eu-first-port-arrivals"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
