# U.S. Supreme Court API: 4 endpoints with pricing and code examples

Call 4 U.S. Supreme Court endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`supremecourt/get-docket`](../models/supremecourt/get-docket.md) | Get U.S. Supreme Court docket records, party names, lower court details, and proceeding timelines using a case docket number or URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=supremecourt%2Fget-docket#inspect) |
| [`supremecourt/list-argument-transcripts`](../models/supremecourt/list-argument-transcripts.md) | Use when retrieving oral argument transcript PDFs, argument dates, and docket numbers for a Supreme Court term. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=supremecourt%2Flist-argument-transcripts#inspect) |
| [`supremecourt/list-orders`](../models/supremecourt/list-orders.md) | Use when retrieving Supreme Court order lists, miscellaneous orders, and PDF links for a term. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=supremecourt%2Flist-orders#inspect) |
| [`supremecourt/list-slip-opinions`](../models/supremecourt/list-slip-opinions.md) | Use when retrieving Supreme Court slip opinions, citations, authoring justices, decision dates, and PDF links for a term. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=supremecourt%2Flist-slip-opinions#inspect) |

## Quick start

[Preview `supremecourt/get-docket` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=supremecourt%2Fget-docket) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "supremecourt/get-docket", "docket": "24-362"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
