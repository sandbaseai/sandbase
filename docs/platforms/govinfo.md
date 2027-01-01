# GovInfo API: 7 endpoints with pricing and code examples

Call 7 GovInfo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`govinfo/browse-collection`](../models/govinfo/browse-collection.md) | Walk the U.S. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fbrowse-collection#inspect) |
| [`govinfo/collections`](../models/govinfo/collections.md) | Discover collection codes for `search`'s `collections` filter or `browse_collection`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fcollections#inspect) |
| [`govinfo/document-details`](../models/govinfo/document-details.md) | After `search`, `uscode_section`, `uscode_section_versions` or `browse_collection` returned a `package_id` (and optionally `granule_id`),… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fdocument-details#inspect) |
| [`govinfo/document-text`](../models/govinfo/document-text.md) | Read the official text of a section, bill, law or other document after `uscode_section`, `uscode_section_versions`, `search` or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fdocument-text#inspect) |
| [`govinfo/search`](../models/govinfo/search.md) | Find documents when you do not have an identifier yet. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fsearch#inspect) |
| [`govinfo/uscode-section`](../models/govinfo/uscode-section.md) | Look up metadata, document links, and granule IDs for a specific US Code citation by title and section number, with optional edition year… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fuscode-section#inspect) |
| [`govinfo/uscode-section-versions`](../models/govinfo/uscode-section-versions.md) | Trace how a section's codified text location evolved across editions, or pick an edition year before calling `uscode_section` or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govinfo%2Fuscode-section-versions#inspect) |

## Quick start

[Preview `govinfo/browse-collection` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=govinfo%2Fbrowse-collection) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "govinfo/browse-collection", "collection": "uscode"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
