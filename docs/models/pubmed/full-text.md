# PubMed Full Text API: pricing, parameters and code examples

`pubmed/full-text` · data API · PubMed · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article` identifiers or `resolve_ids`).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Full text of a PubMed Central article from the NCBI BioC RESTful service (ep-31, `pmcoa.cgi`), which serves the PMC Open Access subset: title, license, article ids, authors, year and every passage (abstract, section headings, paragraphs, table and figure captions) with its section type, in reading order. `availability` is `full_text` when body passages are present, `abstract_only` when the OA record has only front matter (typical for preprints), and `not_in_open_access_subset` when PMC knows the article but does not license its text for the service (then `sections` is empty and ids come from the PMC ID Converter, ep-25). Accepts a PMCID or a `pmc.ncbi.nlm.nih.gov/articles/PMC.../` URL; an unknown PMCID is `not_found`. `max_chars` truncates the concatenated text.

### When to use

Read the body of an open-access paper once you have its PMCID (from `search` with `db=pmc`, `summaries`, `article` identifiers or `resolve_ids`). Publisher-restricted articles only expose the abstract through `article`.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "authors": [
    "Dennis A. Benson"
  ],
  "availability": "full_text",
  "doi": "10.1093/nar/gks1195",
  "first_page": "D36",
  "issue": "Database issue",
  "last_page": "D42",
  "license": "CC BY-NC",
  "license_statement": "This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http://creativecommons.org/licenses/by-nc/3.0/), whic...",
  "observed_at_ms": 1790282901575,
  "pmcid": "PMC3531190",
  "pmid": "23193287",
  "section_count": 7,
  "sections": [
    {
      "offset": 0,
      "section_type": "TITLE",
      "text": "GenBank",
      "type": "front"
    }
  ],
  "title": "GenBank",
  "total_chars": 2547,
  "truncated": true,
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3531190/",
  "volume": "41",
  "year": "2012"
}
```

### Notes

- Data comes from PubMed and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pubmed/full-text.json`](../../../catalog/models/pubmed/full-text.json) · Store page: https://www.sandbase.ai/model/pubmed/full-text
