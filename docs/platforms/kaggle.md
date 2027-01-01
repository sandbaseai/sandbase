# Kaggle API: 12 endpoints with pricing and code examples

Call 12 Kaggle endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`kaggle/competition`](../models/kaggle/competition.md) | Rules, deadlines, evaluation, submission limits, publication or license terms of a named competition. | variable (reference: $0.01) |
| [`kaggle/competitions`](../models/kaggle/competitions.md) | Finding competitions, open ones, prizes and deadlines. | variable (reference: $0.01) |
| [`kaggle/dataset`](../models/kaggle/dataset.md) | License, description, size or freshness of a named dataset. | variable (reference: $0.01) |
| [`kaggle/dataset-files`](../models/kaggle/dataset-files.md) | What files a dataset holds and how large they are, and finding a file for dataset_preview. | variable (reference: $0.01) |
| [`kaggle/dataset-preview`](../models/kaggle/dataset-preview.md) | Checking columns, sample rows, labels or annotation format before choosing a dataset. | variable (reference: $0.01) |
| [`kaggle/datasets`](../models/kaggle/datasets.md) | Finding datasets on a subject. | variable (reference: $0.01) |
| [`kaggle/discussion`](../models/kaggle/discussion.md) | The text of a discussion, or comments on a notebook or report-up. | variable (reference: $0.01) |
| [`kaggle/discussions`](../models/kaggle/discussions.md) | Finding discussions, announcements and reports. | variable (reference: $0.01) |
| [`kaggle/leaderboard`](../models/kaggle/leaderboard.md) | Who won, team ranks and scores, and finding teams' solution reports with their ranks. | variable (reference: $0.01) |
| [`kaggle/notebook`](../models/kaggle/notebook.md) | Code, version, score, inputs or output files of a named notebook. | variable (reference: $0.01) |
| [`kaggle/notebooks`](../models/kaggle/notebooks.md) | Finding notebooks for a competition or dataset, the best scoring or most voted. | variable (reference: $0.01) |
| [`kaggle/writeup`](../models/kaggle/writeup.md) | How a team solved a competition. | variable (reference: $0.01) |

## Quick start

[Preview `kaggle/competition` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kaggle%2Fcompetition) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kaggle/competition", "competition": "rsna-knee-abnormality-detection"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
