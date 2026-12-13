# DOI Metadata API: pricing, parameters and code examples

`doi/metadata` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You need the title, authors, venue, year or a citation for a DOI, or the full CSL/DataCite record.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/metadata", "doi": "10.1038/nature12373"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/metadata', {'doi': '10.1038/nature12373'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/metadata", {
  "doi": "10.1038/nature12373"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/metadata", sandbase.Params{
	"doi": "10.1038/nature12373",
})
```

Same call via the path form: `POST /v1/api/doi/metadata` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `doi` | string | yes | A DOI name such as `10.1038/nature12373`; `doi:` and `https://doi.org/...` forms are accepted.  |
| `style` | string |  | CSL style id for `format: citation`, e.g. `apa` (default), `chicago-author-date`, `ieee`. Pattern: ^[a-z0-9-]{1,64}$.  |
| `format` | string |  | `csl_json` (default; all agencies), `bibtex`, `citation` (formatted text, see `style`), `rdf_xml`, `unixref_xml` (Crossref only), `datacite_json` (DataCite only).  |
| `include_references` | boolean |  | Keep the CSL `reference` list in `document` (can be large).  |

## Details

Bibliographic metadata for a DOI through doi.org content negotiation: `GET https://doi.org/{doi}` with an `Accept` header, following the 302 to the registration agency's metadata service (api.crossref.org, data.crosscite.org, data.medra.org, japanlinkcenter.org, data.doi.or.kr, proxy.eidr.org). CSL JSON (every agency) and DataCite JSON are parsed and summarised; BibTeX, formatted citations, RDF/XML and UNIXREF XML are returned as text.

### When to use

You need the title, authors, venue, year or a citation for a DOI, or the full CSL/DataCite record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/metadata" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"doi": "10.1038/nature12373"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `doi` | string | Yes | A DOI name such as `10.1038/nature12373`; `doi:` and `https://doi.org/...` forms are accepted. |
| `format` | string | No | `csl_json` (default; all agencies), `bibtex`, `citation` (formatted text, see `style`), `rdf_xml`, `unixref_xml` (Crossref only), `datacite_json` (DataCite only). |
| `include_references` | boolean | No | Keep the CSL `reference` list in `document` (can be large). |
| `style` | string | No | CSL style id for `format: citation`, e.g. `apa` (default), `chicago-author-date`, `ieee`. Pattern: ^[a-z0-9-]{1,64}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accept": "application/vnd.citationstyles.csl+json",
  "content_type": "application/vnd.citationstyles.csl+json; charset=utf-8",
  "document": {
    "DOI": "10.5438/0012",
    "URL": "https://schema.datacite.org/meta/kernel-4.0/index.html",
    "abstract": "1 Introduction\n1.1 The DataCite Consortium\n1.2 DataCite Community Participation\n1.3 The Metadata Schema\n1.4 Version 4.0 Update\n2 DataCite Metadata Properties...",
    "author": [
      {
        "literal": "DataCite Metadata Working Group"
      }
    ],
    "container-title": "DataCite e.V.",
    "contributor": [
      {
        "family": "Starr",
        "given": "Joan"
      }
    ],
    "editor": [
      {
        "family": "Ashton",
        "given": "Jan"
      }
    ],
    "id": "https://doi.org/10.5438/0012",
    "issued": {
      "date-parts": [
        [
          2016
        ]
      ]
    },
    "language": "en",
    "publisher": "DataCite e.V.",
    "title": "DataCite Metadata Schema Documentation for the Publication and Citation of Research Data v4.0",
    "type": "article-journal"
  },
  "doi": "10.5438/0012",
  "format": "csl_json",
  "observed_at_ms": 1790282612633,
  "reference_count": null,
  "registration_agency": "DataCite",
  "source_url": "https://data.crosscite.org/10.5438%2F0012",
  "summary": {
    "authors": [
      "DataCite Metadata Working Group"
    ],
    "container_title": "DataCite e.V.",
    "publisher": "DataCite e.V.",
    "title": "DataCite Metadata Schema Documentation for the Publication and Citation of Research Data v4.0",
    "type": "article-journal",
    "url": "https://schema.datacite.org/meta/kernel-4.0/index.html",
    "year": 2016
  },
  "text": null
}
```

### Notes

- Data comes from DOI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/metadata.json`](../../../catalog/models/doi/metadata.json) · Store page: https://www.sandbase.ai/model/doi/metadata
