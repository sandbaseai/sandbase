# Federal Reserve Board API: 7 endpoints with pricing and code examples

Call 7 Federal Reserve Board endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`federalreserve/calendar`](../models/federalreserve/calendar.md) | See what the Federal Reserve Board has scheduled (or held) in a given month: upcoming speeches, the next FOMC meeting, release dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Fcalendar#inspect) |
| [`federalreserve/data-series`](../models/federalreserve/data-series.md) | Pull Federal Reserve statistical release data (H.15 interest rates, H.10 exchange rates, G.19 consumer credit, Z.1 financial accounts...)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Fdata-series#inspect) |
| [`federalreserve/fomc-meetings`](../models/federalreserve/fomc-meetings.md) | Find FOMC meeting dates and the statement, minutes or projections documents for a meeting; pass a statement URL's slug to `press_release`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Ffomc-meetings#inspect) |
| [`federalreserve/press-release`](../models/federalreserve/press-release.md) | Read the text of an FOMC statement, enforcement action or other announcement whose slug came from `press_releases`, `fomc_meetings` or a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Fpress-release#inspect) |
| [`federalreserve/press-releases`](../models/federalreserve/press-releases.md) | Find recent Federal Reserve Board announcements (FOMC statements, enforcement actions, banking orders, regulatory policy) and the slug to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Fpress-releases#inspect) |
| [`federalreserve/speech`](../models/federalreserve/speech.md) | Read the full text of a speech or testimony whose slug came from `speeches`, `calendar` or a pasted URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Fspeech#inspect) |
| [`federalreserve/speeches`](../models/federalreserve/speeches.md) | List recent policy speeches or testimony by a given official or in a date range and get the slug to pass to `speech`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=federalreserve%2Fspeeches#inspect) |

## Quick start

[Preview `federalreserve/calendar` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=federalreserve%2Fcalendar) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "federalreserve/calendar", "month": "2026-09"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
