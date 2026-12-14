# PubMed Resolve Ids API: pricing, parameters and code examples

`pubmed/resolve-ids` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/resolve-ids", "ids": ["32122959"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/resolve-ids', {'ids': ['32122959']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/resolve-ids", {
  "ids": [
    "32122959"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/resolve-ids", sandbase.Params{
	"ids": []any{"32122959"},
})
```

Same call via the path form: `POST /v1/api/pubmed/resolve-ids` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | array | yes | Identifiers of one type: PMIDs (`37742320`), PMCIDs (`PMC10755176`), DOIs (`10.1093/icb/icad123`) or manuscript ids (`NIHMS...`).  |
| `idtype` | string |  | Type of every id in `ids`; inferred from their form when omitted.  |

## Details

This API resolves and converts identifiers between PMIDs, PMCIDs, DOIs, and NIHMS manuscript IDs for articles archived in PubMed Central (PMC). It takes a list of up to 200 identifiers of a single type along with an optional identifier type parameter. For each recognized identifier, it returns all corresponding alternate IDs and canonical URLs.

### Use cases

- Convert a list of DOIs into PMIDs before querying article metadata.
- Translate PMIDs into PMCIDs to fetch open-access manuscripts.
- Map NIHMS manuscript accession numbers to published PubMed and PMC records.
- Obtain direct PubMed and PMC web URLs for a batch of known publication IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/resolve-ids" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["32122959"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ids` | array<string> | Yes | Identifiers of one type: PMIDs (`37742320`), PMCIDs (`PMC10755176`), DOIs (`10.1093/icb/icad123`) or manuscript ids (`NIHMS...`). |
| `idtype` | string | No | Type of every id in `ids`; inferred from their form when omitted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "idtype": "pmid",
  "matched_count": 1,
  "observed_at_ms": 1797239589232,
  "records": [
    {
      "doi": "10.1534/g3.120.401133",
      "error": null,
      "pmc_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7144067/",
      "pmcid": "PMC7144067",
      "pmid": "32122959",
      "pubmed_url": "https://pubmed.ncbi.nlm.nih.gov/32122959/",
      "requested_id": "32122959",
      "status": "ok"
    }
  ],
  "unmatched": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `idtype` | The resolved identifier type used for the input query, such as 'pmid', 'pmcid', or 'doi'. |
| `matched_count` | The total number of submitted identifiers that successfully resolved to records. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the conversion was processed. |
| `records[].requested_id` | The original identifier string submitted in the request array. |
| `records[].status` | Resolution status for the record, returning 'ok' on success or 'error' on failure. |
| `records[].pmid` | The standard numeric PubMed identifier associated with the article. |
| `records[].pmcid` | The PubMed Central identifier prefixed with 'PMC'. |
| `records[].doi` | The Digital Object Identifier (DOI) assigned to the article. |
| `records[].pubmed_url` | The canonical web URL for the abstract on PubMed. |
| `records[].pmc_url` | The canonical web URL for the full text on PubMed Central. |

### Notes

- Accepts up to 200 identifiers per request, but all identifiers in a single call must share the same type.
- Identifier type (`idtype`) is automatically inferred if omitted based on format patterns (e.g., prefix `PMC` for PMCIDs, `10.x` prefixes for DOIs, or numeric strings for PMIDs).
- Only articles indexed in PubMed Central can be resolved; valid PMIDs that lack a PMC archive record will return in the `unmatched` list.
- Resolved PMCIDs can be used downstream to retrieve manuscript content via [pubmed/full-text](/apis/pubmed/full-text), while PMIDs can be passed to [pubmed/article](/apis/pubmed/article).
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/resolve-ids.json`](../../../catalog/models/pubmed/resolve-ids.json) · Store page: https://www.sandbase.ai/model/pubmed/resolve-ids
