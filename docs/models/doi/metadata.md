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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accept": "application/vnd.citationstyles.csl+json",
  "content_type": "application/vnd.citationstyles.csl+json",
  "document": {
    "DOI": "10.1038/nature12373",
    "ISSN": [
      "0028-0836"
    ],
    "URL": "http://dx.doi.org/10.1038/nature12373",
    "alternative-id": [
      "BFnature12373"
    ],
    "author": [
      {
        "affiliation": [],
        "family": "Kucsko",
        "given": "G.",
        "role": [
          {
            "role": "author",
            "vocabulary": "crossref"
          }
        ],
        "sequence": "first"
      }
    ],
    "container-title": "Nature",
    "container-title-short": "Nature",
    "content-domain": {
      "crossmark-restriction": false,
      "domain": []
    },
    "created": {
      "date-parts": [
        [
          2013
        ]
      ],
      "date-time": "2013-07-30T08:59:50Z",
      "timestamp": 1375174790000
    },
    "deposited": {
      "date-parts": [
        [
          2023
        ]
      ],
      "date-time": "2023-05-18T14:13:47Z",
      "timestamp": 1684419227000
    },
    "indexed": {
      "date-parts": [
        [
          2026
        ]
      ],
      "date-time": "2026-12-13T03:28:54Z",
      "timestamp": 1797132534341,
      "version": "4.11.3"
    },
    "is-referenced-by-count": 1887,
    "issue": "7460",
    "issued": {
      "date-parts": [
        [
          2013
        ]
      ]
    },
    "journal-issue": {
      "issue": "7460",
      "published-print": {
        "date-parts": [
          [
            2013
          ]
        ]
      }
    },
    "language": "en",
    "license": [
      {
        "URL": "http://www.springer.com/tdm",
        "content-version": "tdm",
        "delay-in-days": 0,
        "start": {
          "date-parts": [
            [
              2013
            ]
          ],
          "date-time": "2013-07-31T00:00:00Z",
          "timestamp": 1375228800000
        }
      }
    ],
    "link": [
      {
        "URL": "http://www.nature.com/articles/nature12373.pdf",
        "content-type": "application/pdf",
        "content-version": "vor",
        "intended-application": "text-mining"
      }
    ],
    "member": "297",
    "original-title": [],
    "page": "54-58",
    "prefix": "10.1038",
    "published": {
      "date-parts": [
        [
          2013
        ]
      ]
    },
    "published-online": {
      "date-parts": [
        [
          2013
        ]
      ]
    },
    "published-print": {
      "date-parts": [
        [
          2013
        ]
      ]
    },
    "publisher": "Springer Science and Business Media LLC",
    "reference-count": 30,
    "references-count": 30,
    "relation": {},
    "resource": {
      "primary": {
        "URL": "https://www.nature.com/articles/nature12373"
      }
    },
    "score": 1,
    "short-title": [],
    "source": "Crossref",
    "subject": [],
    "subtitle": [],
    "title": "Nanometre-scale thermometry in a living cell",
    "type": "journal-article",
    "volume": "500"
  },
  "doi": "10.1038/nature12373",
  "format": "csl_json",
  "observed_at_ms": 1797150537966,
  "reference_count": 30,
  "registration_agency": "Crossref",
  "source_url": "https://api.crossref.org/v1/works/10.1038%2Fnature12373/transform",
  "summary": {
    "authors": [
      "G. Kucsko"
    ],
    "container_title": "Nature",
    "publisher": "Springer Science and Business Media LLC",
    "title": "Nanometre-scale thermometry in a living cell",
    "type": "journal-article",
    "url": "http://dx.doi.org/10.1038/nature12373",
    "year": 2013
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
