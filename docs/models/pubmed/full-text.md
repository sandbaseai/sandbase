# PubMed Full Text API: pricing, parameters and code examples

`pubmed/full-text` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article` identifiers or `resolve_ids`).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubmed/full-text"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pubmed/full-text', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pubmed/full-text", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pubmed/full-text", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pubmed/full-text` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | PMC article URL, e.g. `https://pmc.ncbi.nlm.nih.gov/articles/PMC3531190/`. Exactly one of `pmcid` and `url`.  |
| `pmcid` | string |  | PMC identifier with or without the `PMC` prefix (e.g. `PMC3531190`). Pattern: ^(PMC\|pmc)?[0-9]{1,9}$.  |
| `max_chars` | number |  | Stop adding passages once the returned text reaches this many characters (`truncated` becomes true).  |

## Details

This API retrieves the full structured text and passage metadata for open-access papers hosted in PubMed Central (PMC). It requires either a numeric PMCID or a PMC article URL to locate the paper. When available, it returns section headings, paragraphs, and captions organized in reading order.

### Use cases

- Extracting methods and results sections from PMC papers for automated literature reviews.
- Parsing figure and table captions across open-access research to build domain-specific datasets.
- Retrieving clean body text for PMC articles discovered via search APIs.
- Truncating full paper contents to a strict character budget to feed into language model context windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pubmed/full-text" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `max_chars` | number | No | Stop adding passages once the returned text reaches this many characters (`truncated` becomes true). |
| `pmcid` | string | No | PMC identifier with or without the `PMC` prefix (e.g. `PMC3531190`). Pattern: ^(PMC/pmc)?[0-9]{1,9}$. |
| `url` | string | No | PMC article URL, e.g. `https://pmc.ncbi.nlm.nih.gov/articles/PMC3531190/`. Exactly one of `pmcid` and `url`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "cb0765b7d0076534000f5370ae4a63190d14e8e39ee69bd4092f05647f9c88e2",
      "capability": "publications/full_text",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: one of `pmcid` or `url` is required",
        "status": 400
      },
      "feedbackRef": "a2RXUgDPABm",
      "feedbackToken": "v1.WyJjYjA3NjViN2QwMDc2NTM0MDAwZjUzNzBhZTRhNjMxOTBkMTRlOGUzOWVlNjliZDQwOTJmMDU2NDdmOWM4OGUyIiwicHVibWVkLW5jYmktbmxtLW5paC1nb3YiLCJwdWJsaWNhdGlvbnMvZnVsbF90ZX...",
      "provider": "pubmed-ncbi-nlm-nih-gov",
      "providerRequestId": "974594b1-70cb-4316-ac5b-0af4ffbb762d",
      "workflowRunId": "974594b1-70cb-4316-ac5b-0af4ffbb762d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects corresponding to the API execution. |
| `alexandria[].alexandriaId` | Unique internal identifier for the processed request. |
| `alexandria[].capability` | The specific capability invoked, such as `publications/full_text`. |
| `alexandria[].error.code` | Error code string returned when input parameters fail validation, such as `invalid_option`. |
| `alexandria[].error.message` | Human-readable explanation of the validation or processing failure. |
| `alexandria[].error.status` | HTTP status code integer representing the error, such as 400. |
| `alexandria[].provider` | The upstream data provider service identifier. |
| `alexandria[].workflowRunId` | Unique identifier for the underlying execution workflow. |

### Notes

- Exactly one identifier parameter is required: either `pmcid` (with or without the `PMC` prefix, e.g., `PMC3531190`) or a full PMC article `url`.
- Set `max_chars` to stop parsing passages and cap response length once the concatenated text reaches that character limit.
- If an article is not part of the PMC Open Access subset, section body passages will not be available; retrieve basic citation metadata and abstracts using [pubmed/article](/apis/pubmed/article).
- To look up a paper's PMCID from a PubMed ID or DOI before calling this endpoint, use [pubmed/resolve-ids](/apis/pubmed/resolve-ids).
- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/full-text.json`](../../../catalog/models/pubmed/full-text.json) · Store page: https://www.sandbase.ai/model/pubmed/full-text
