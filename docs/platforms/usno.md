# USNO API: 5 endpoints with pricing and code examples

Call 5 USNO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aa-usno-navy-mil/moon-phases`](../models/aa-usno-navy-mil/moon-phases.md) | When is the next full moon or new moon, list the full moons of 2027, how many days until the first quarter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aa-usno-navy-mil%2Fmoon-phases#inspect) |
| [`aa-usno-navy-mil/seasons`](../models/aa-usno-navy-mil/seasons.md) | When does spring or winter start, what time is the equinox, when is Earth closest to the Sun. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aa-usno-navy-mil%2Fseasons#inspect) |
| [`aa-usno-navy-mil/solar-eclipse-local`](../models/aa-usno-navy-mil/solar-eclipse-local.md) | Will I see the eclipse from my city, how much of the Sun was covered in Dallas on 2024-04-08, when did totality start. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aa-usno-navy-mil%2Fsolar-eclipse-local#inspect) |
| [`aa-usno-navy-mil/solar-eclipses-in-year`](../models/aa-usno-navy-mil/solar-eclipses-in-year.md) | Which solar eclipses happen in 2027, when is the next total solar eclipse, find the date to pass to solar_eclipse_local. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aa-usno-navy-mil%2Fsolar-eclipses-in-year#inspect) |
| [`aa-usno-navy-mil/sun-moon-day`](../models/aa-usno-navy-mil/sun-moon-day.md) | Questions like what time is sunset in Paris on a date, when does civil twilight end, golden-hour planning, how long is the day, when does… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=aa-usno-navy-mil%2Fsun-moon-day#inspect) |

## Quick start

[Preview `aa-usno-navy-mil/moon-phases` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aa-usno-navy-mil%2Fmoon-phases) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aa-usno-navy-mil/moon-phases", "year": 2027}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
