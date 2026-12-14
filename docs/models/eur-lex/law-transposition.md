# EUR-Lex Law Transposition API: pricing, parameters and code examples

`eur-lex/law-transposition` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals with first/last measure dates, and a paginated list of the measures themselves…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-transposition"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-transposition', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-transposition", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-transposition", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-transposition` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Type.  |
| `year` | number |  | Year.  |
| `celex` | string |  | Celex.  |
| `limit` | number |  | Limit.  |
| `number` | number |  | Number.  |
| `offset` | number |  | Offset.  |
| `country` | string |  | EU/EEA Member State, ISO 3166-1 alpha-2 (DE, FR, ...).  |

## Details

National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals with first/last measure dates, and a paginated list of the measures themselves (national title, act type, dates, national gazette reference, Commission MNE reference, national URL). Optional `country` filter (ISO alpha-2). Regulations have no transposition measures and return an explanatory warning.

### When to use

National transposition measures (NIM) that Member States notified for one EU directive (by CELEX or type/year/number): per-country totals with first/last measure dates, and a paginated list of the measures themselves (national title, act type, dates, national gazette reference, Commission MNE reference, national URL). Optional `country` filter (ISO alpha-2). Regulations have no transposition measures and return an explanatory warning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-transposition" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `celex` | string | No | Celex. |
| `country` | string | No | EU/EEA Member State, ISO 3166-1 alpha-2 (DE, FR, ...). |
| `limit` | number | No | Limit. |
| `number` | number | No | Number. |
| `offset` | number | No | Offset. |
| `type` | string | No | Type. |
| `year` | number | No | Year. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "by_country": [
    {
      "country": "AT",
      "country_iso3": "AUT",
      "country_name": "Austria",
      "first_measure_date": "1975-12-30",
      "last_measure_date": "2025-08-04",
      "last_notified": "2025-08-06",
      "measures": 32
    }
  ],
  "celex": "32019L1937",
  "count": 17,
  "country_filter": "DE",
  "limit": 50,
  "member_states_with_measures": 27,
  "next_offset": null,
  "observed_at_ms": 1789440331466,
  "offset": 0,
  "records": [
    {
      "act_type": "Gesetz",
      "celex": "72019L1937DEU_202305414",
      "cellar_uri": "http://publications.europa.eu/resource/cellar/35d63afa-6e63-4055-9312-99bab0808635",
      "commission_reference": "MNE(2023)05414",
      "country": "DE",
      "country_iso3": "DEU",
      "country_name": "Germany",
      "date_document": "2023-06-02",
      "date_entry_into_force": "2023-07-02",
      "date_notified": "2023-10-24",
      "declaration_of_transposition": null,
      "member_state_reference": null,
      "national_official_journal": {
        "date": "2023-06-02",
        "name": null,
        "number": "140",
        "page": "00001-00019"
      },
      "national_url": null,
      "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:72019L1937DEU_202305414",
      "title": "Gesetz für einen besseren Schutz hinweisgebender Personen sowie zur Umsetzung der Richtlinie zum Schutz von Personen, die Verstöße gegen das Unionsrecht melden"
    }
  ],
  "source_url": "https://eur-lex.europa.eu/EN/NIM/?uri=CELEX:32019L1937",
  "total_measures": 517,
  "warnings": []
}
```

### Notes

- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-transposition.json`](../../../catalog/models/eur-lex/law-transposition.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-transposition
