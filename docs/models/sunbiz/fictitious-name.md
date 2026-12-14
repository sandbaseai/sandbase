# Florida Sunbiz Fictitious Name API: pricing, parameters and code examples

`sunbiz/fictitious-name` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a DBA registration number from fictitious_names or fictitious_names_by_owner to its owning entity or individual.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/fictitious-name", "registration_number": "G20000029235"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/fictitious-name', {'registration_number': 'G20000029235'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sunbiz/fictitious-name", {
  "registration_number": "G20000029235"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sunbiz/fictitious-name", sandbase.Params{
	"registration_number": "G20000029235",
})
```

Same call via the path form: `POST /v1/api/sunbiz/fictitious-name` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `registration_number` | string | yes | Fictitious name registration number, G followed by 11 digits. Pattern: ^[Gg][0-9]{11}$.  |

## Details

This API retrieves detailed Florida fictitious name (DBA) registration records using a Sunbiz registration number. It returns the DBA's registration status, effective dates, county, mailing address, listed owners with their identifiers, and document image references. If the specified registration number is not present in the registry, the lookup returns a not_found error.

### Use cases

- Verify whether a Florida DBA registration is currently active or expired.
- Identify the legal business entity or individual registered as the owner of a trade name.
- Extract an owner's Florida entity document number to look up their main corporate profile.
- Retrieve direct Sunbiz links to view original filed fictitious name registration documents.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/fictitious-name" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"registration_number": "G20000029235"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `registration_number` | string | Yes | Fictitious name registration number, G followed by 11 digits. Pattern: ^[Gg][0-9]{11}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "county": "PALM BEACH",
  "current_owners": 1,
  "document_images": [
    {
      "label": "03/06/2020 -- Fictitious Name Filing",
      "url": "http://www.sunbiz.org/FIC/2020/0306/80839238.tif"
    }
  ],
  "events_filed": null,
  "expiration_date": "12/31/2025",
  "fei_ein": null,
  "filed_date": "03/06/2020",
  "filing_history_url": null,
  "filing_information": {
    "County": "PALM BEACH",
    "Current Owners": "1",
    "Events Filed": "NONE",
    "Expiration Date": "12/31/2025",
    "FEI/EIN Number": "NONE",
    "Filed Date": "03/06/2020",
    "Registration Number": "G20000029235",
    "Status": "EXPIRED",
    "Total Pages": "1"
  },
  "mailing_address": "174 GLADES RD, BOCA RATON, FL 33432",
  "name": "PRIORITY ONE SIGNS",
  "observed_at_ms": 1797168200633,
  "owners": [
    {
      "address": "174 GLADES RD, BOCA RATON, FL 33432",
      "document_number": "P18000024094",
      "fei_ein": "61-1873174",
      "name": "BOCA SIGNS, INC"
    }
  ],
  "registration_number": "G20000029235",
  "scope": "Florida fictitious name registration record. Owner document numbers feed the `entity` function; document image links are references, not downloaded files.",
  "source_url": "https://dos.sunbiz.org/scripts/ficidet.exe",
  "status": "EXPIRED",
  "total_pages": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `registration_number` | The official Florida fictitious name registration identifier, formatted as 'G' followed by 11 digits. |
| `name` | The registered fictitious name or DBA. |
| `status` | The current registration status on Florida Sunbiz, such as 'EXPIRED' or 'ACTIVE'. |
| `filed_date` | The date the fictitious name was officially filed, formatted as MM/DD/YYYY. |
| `expiration_date` | The expiration date of the fictitious name registration, formatted as MM/DD/YYYY. |
| `county` | The Florida county where the fictitious name is registered. |
| `mailing_address` | The mailing address recorded for the fictitious name filing. |
| `owners[].name` | The legal name of the entity or individual that owns the fictitious name. |
| `owners[].document_number` | The Florida Department of State charter or document number of the owning entity, if applicable. |
| `document_images[].url` | Direct URL linking to an image file (typically TIFF format) of the original paper filing. |

### Notes

- The `registration_number` parameter is case-insensitive but must match the pattern `^[Gg][0-9]{11}$`.
- You can take the `owners[].document_number` value and query [sunbiz/entity](/apis/sunbiz/entity) to inspect the owning company's full corporate filing.
- Registration numbers not found in the Sunbiz database result in a `not_found` error rather than an empty payload.
- Use [sunbiz/fictitious-names](/apis/sunbiz/fictitious-names) or [sunbiz/fictitious-names-by-owner](/apis/sunbiz/fictitious-names-by-owner) to discover valid registration numbers prior to calling this endpoint.
- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/fictitious-name.json`](../../../catalog/models/sunbiz/fictitious-name.json) · Store page: https://www.sandbase.ai/model/sunbiz/fictitious-name
