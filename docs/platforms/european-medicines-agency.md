# European Medicines Agency API: 6 endpoints with pricing and code examples

Call 6 European Medicines Agency endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ema-europa-eu/applications`](../models/ema-europa-eu/applications.md) | List applications for new human medicines under evaluation by EMA's CHMP, from EMA's monthly list: INN or common name, substance type, EMA… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ema-europa-eu%2Fapplications#inspect) |
| [`ema-europa-eu/documents`](../models/ema-europa-eu/documents.md) | List EMA documents for centrally authorised medicines: EPAR public assessment reports, product information (SmPC and package leaflet),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ema-europa-eu%2Fdocuments#inspect) |
| [`ema-europa-eu/medicines`](../models/ema-europa-eu/medicines.md) | Search medicines evaluated through EMA's centralised procedure (EU EPAR medicine pages): name, EMA product number, status (Authorised,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ema-europa-eu%2Fmedicines#inspect) |
| [`ema-europa-eu/opinions`](../models/ema-europa-eu/opinions.md) | Search the outcomes of EMA's scientific committees on centralised applications: CHMP (human) and CVMP (veterinary) opinions on new… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ema-europa-eu%2Fopinions#inspect) |
| [`ema-europa-eu/orphan-designations`](../models/ema-europa-eu/orphan-designations.md) | Search EU orphan designations: EU/3 designation number, active substance, the rare condition (intended use), status and designation or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ema-europa-eu%2Forphan-designations#inspect) |
| [`ema-europa-eu/shortages`](../models/ema-europa-eu/shortages.md) | Search medicine supply shortages assessed by EMA: medicine, INN, status (Shortage ongoing, Shortage resolved, Medicine discontinued),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ema-europa-eu%2Fshortages#inspect) |

## Quick start

[Preview `ema-europa-eu/applications` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ema-europa-eu%2Fapplications) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ema-europa-eu/applications"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
