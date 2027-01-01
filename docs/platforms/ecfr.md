# eCFR API: 7 endpoints with pricing and code examples

Call 7 eCFR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ecfr/agencies`](../models/ecfr/agencies.md) | To find an agency's slug for search's agency_slugs filter, or to see which CFR chapters an agency owns. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Fagencies#inspect) |
| [`ecfr/corrections`](../models/ecfr/corrections.md) | To audit the published text of a title: what was wrong, where, and when it was fixed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Fcorrections#inspect) |
| [`ecfr/search`](../models/ecfr/search.md) | To find which CFR sections mention a term, optionally as the CFR stood on a past date (date) or restricted to one agency (agency_slugs… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Fsearch#inspect) |
| [`ecfr/section`](../models/ecfr/section.md) | To read a regulation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Fsection#inspect) |
| [`ecfr/structure`](../models/ecfr/structure.md) | To enumerate the sections of a part or the parts of a title before calling section or versions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Fstructure#inspect) |
| [`ecfr/titles`](../models/ecfr/titles.md) | Start here for provenance: which date the eCFR is current through and when each title last changed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Ftitles#inspect) |
| [`ecfr/versions`](../models/ecfr/versions.md) | To see when a section changed and which dates to pass to section for each historical version, or to list everything amended in a part… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecfr%2Fversions#inspect) |

## Quick start

[Preview `ecfr/agencies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ecfr%2Fagencies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecfr/agencies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
