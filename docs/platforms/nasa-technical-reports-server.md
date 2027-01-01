# NASA Technical Reports Server API: 3 endpoints with pricing and code examples

Call 3 NASA Technical Reports Server endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ntrs-nasa/get-report`](../models/ntrs-nasa/get-report.md) | Citing a NASA report, getting its PDF link, or checking whether its full text is public before get_report_text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ntrs-nasa%2Fget-report#inspect) |
| [`ntrs-nasa/get-report-text`](../models/ntrs-nasa/get-report-text.md) | Reading or quoting the content of a NASA technical report found with search_reports, such as specifications, equations or design figures,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ntrs-nasa%2Fget-report-text#inspect) |
| [`ntrs-nasa/search-reports`](../models/ntrs-nasa/search-reports.md) | Finding NASA engineering and science reports, technical memoranda, contractor reports or conference papers on a topic, by an author or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ntrs-nasa%2Fsearch-reports#inspect) |

## Quick start

[Preview `ntrs-nasa/get-report` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ntrs-nasa%2Fget-report) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ntrs-nasa/get-report", "id": "19830007081"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
