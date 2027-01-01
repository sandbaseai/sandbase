# Launch Library 2 API: 6 endpoints with pricing and code examples

Call 6 Launch Library 2 endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ll-thespacedevs/active-expeditions`](../models/ll-thespacedevs/active-expeditions.md) | Who is aboard the ISS or Tiangong now, who commands it, and recent spacewalks. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ll-thespacedevs%2Factive-expeditions#inspect) |
| [`ll-thespacedevs/get-launch`](../models/ll-thespacedevs/get-launch.md) | Live countdown and Go/Hold status for one launch, such as Starship Flight 15, or its webcast and latest change. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ll-thespacedevs%2Fget-launch#inspect) |
| [`ll-thespacedevs/people-in-space`](../models/ll-thespacedevs/people-in-space.md) | How many and which people are in space now, or an astronaut's agency and experience. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ll-thespacedevs%2Fpeople-in-space#inspect) |
| [`ll-thespacedevs/previous-launches`](../models/ll-thespacedevs/previous-launches.md) | Launch history and outcomes: the last flights of a rocket or provider, failures in a period, or a past launch's id before get_launch for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ll-thespacedevs%2Fprevious-launches#inspect) |
| [`ll-thespacedevs/upcoming-events`](../models/ll-thespacedevs/upcoming-events.md) | The next docking, spacewalk, static fire or flyby, or what is scheduled at the ISS. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ll-thespacedevs%2Fupcoming-events#inspect) |
| [`ll-thespacedevs/upcoming-launches`](../models/ll-thespacedevs/upcoming-launches.md) | Finding the next launches of a provider or rocket, or a launch's id before get_launch. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ll-thespacedevs%2Fupcoming-launches#inspect) |

## Quick start

[Preview `ll-thespacedevs/active-expeditions` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ll-thespacedevs%2Factive-expeditions) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ll-thespacedevs/active-expeditions"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
