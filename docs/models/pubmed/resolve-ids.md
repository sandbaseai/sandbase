# PubMed Resolve Ids API: pricing, parameters and code examples

`pubmed/resolve-ids` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/resolve-ids", "ids": ["[\"37742320\"]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/resolve-ids', {'ids': ['["37742320"]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/resolve-ids", {
  "ids": [
    "[\"37742320\"]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/resolve-ids", sandbase.Params{
	"ids": []any{"[\"37742320\"]"},
})
```

Same call via the path form: `POST /v1/api/pubmed/resolve-ids` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ids` | array | yes | Identifiers of one type: PMIDs (`37742320`), PMCIDs (`PMC10755176`), DOIs (`10.1093/icb/icad123`) or manuscript ids (`NIHMS...`).  |
| `idtype` | string |  | Type of every id in `ids`; inferred from their form when omitted.  |

## Details

Convert between PMIDs, PMCIDs, DOIs and NIHMS manuscript ids with the PMC ID Converter API (ep-25), up to 200 ids per call of one type. `idtype` is inferred when omitted (`PMC...` = pmcid, `10.x/...` = doi, digits = pmid). Each record carries every id PMC knows plus the PubMed and PMC page URLs; ids PMC does not know appear with `status: error` and in `unmatched`. When nothing resolves the result is `not_found`. Note the converter only knows articles that are in PMC: a valid PMID for an article without a PMC copy is reported as unmatched.

### When to use

Turn a DOI into a PMID before calling `article`, or a PMID into a PMCID before calling `full_text`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/resolve-ids" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ids": ["[\"37742320\"]"]}'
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
  "alexandria": [
    {
      "alexandriaId": "e4a1b6c73cce78b5cbd12d4919be7326af51fa6ddd3774fe2f9fc3bf54affa16",
      "capability": "publications/resolve_ids",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: ids/0: cannot tell whether `[\"37742320\"]` is a PMID, PMCID, DOI or manuscript id; pass `idtype`",
        "status": 400
      },
      "feedbackRef": "ajrqPS59Hnn",
      "feedbackToken": "v1.WyJlNGExYjZjNzNjY2U3OGI1Y2JkMTJkNDkxOWJlNzMyNmFmNTFmYTZkZGQzNzc0ZmUyZjlmYzNiZjU0YWZmYTE2IiwicHVibWVkLW5jYmktbmxtLW5paC1nb3YiLCJwdWJsaWNhdGlvbnMvcmVzb2x2ZV...",
      "provider": "pubmed-ncbi-nlm-nih-gov",
      "providerRequestId": "69a7c137-7612-4415-b2f3-9d8064ba3789",
      "workflowRunId": "69a7c137-7612-4415-b2f3-9d8064ba3789"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from PubMed through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/resolve-ids.json`](../../../catalog/models/pubmed/resolve-ids.json) · Store page: https://www.sandbase.ai/model/pubmed/resolve-ids
