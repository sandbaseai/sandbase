# NIH 3D API: 3 endpoints with pricing and code examples

Call 3 NIH 3D endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`threed-nih/get-entry`](../models/threed-nih/get-entry.md) | Read files, formats, polygon counts, download links and licence of an entry found with search or pasted as a 3d.nih.gov/entries/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=threed-nih%2Fget-entry#inspect) |
| [`threed-nih/list-collections`](../models/threed-nih/list-collections.md) | Discover collection slugs (Heart Library, Human Reference Atlas, 3D Pollen Library, COVID-19 Response, ...) before searching within one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=threed-nih%2Flist-collections#inspect) |
| [`threed-nih/search`](../models/threed-nih/search.md) | Find 3D models of an organ, molecule, pathogen or device, or list a collection or licence, then call get_entry for files, formats, polygon… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=threed-nih%2Fsearch#inspect) |

## Quick start

[Preview `threed-nih/get-entry` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=threed-nih%2Fget-entry) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threed-nih/get-entry", "id": "3DPX-021281"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
