# Internet Archive API: 8 endpoints with pricing and code examples

Call 8 Internet Archive endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`internet-archive/get-audio`](../models/internet-archive/get-audio.md) | After search_audio, or for a pasted archive.org/details/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=internet-archive%2Fget-audio#inspect) |
| [`internet-archive/get-text`](../models/internet-archive/get-text.md) | After search_text, or for a pasted archive.org/details/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=internet-archive%2Fget-text#inspect) |
| [`internet-archive/search-audio`](../models/internet-archive/search-audio.md) | Find recordings on archive.org: "CC-BY field recordings of rain from radio aporee", "public-domain 78rpm jazz", "live recordings of a band". | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=internet-archive%2Fsearch-audio#inspect) |
| [`internet-archive/search-collections`](../models/internet-archive/search-collections.md) | Discover where recordings live: "field recordings collections", "old-time radio", "netlabels". | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=internet-archive%2Fsearch-collections#inspect) |
| [`internet-archive/search-text`](../models/internet-archive/search-text.md) | Find where words or a phrase appear inside scanned texts: "Melody Maker interview 1995 Oasis", "a review of a 1966 album in music… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=internet-archive%2Fsearch-text#inspect) |
| [`wayback-machine/content`](../models/wayback-machine/content.md) | Retrieve readable static text and title from an exact archived HTML capture, or the verbatim text of a plain-text, XML/RSS or JSON… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wayback-machine%2Fcontent#inspect) |
| [`wayback-machine/history`](../models/wayback-machine/history.md) | Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wayback-machine%2Fhistory#inspect) |
| [`wayback-machine/oldest`](../models/wayback-machine/oldest.md) | Find when a website first appeared in the Internet Archive, or get its oldest archived page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wayback-machine%2Foldest#inspect) |

## Quick start

[Preview `internet-archive/get-audio` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=internet-archive%2Fget-audio) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "internet-archive/get-audio", "identifier": "aporee_11681_13735"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
