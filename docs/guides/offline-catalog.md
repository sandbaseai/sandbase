# Read a SandBase model schema offline with Python

From the repository root, inspect a web search API without a key or network access.

```sh
python3 examples/python/import_catalog.py --show exa/search
```

For the full JSON record, look up the exact API ID in [the index](../../catalog/index.json). Resolve its `record` path from the repository root. For example, a model ID ending in `:free` can have a filename ending in `~3Afree.json` so that Windows can check it out.

```python
import json
from pathlib import Path

rows = json.loads(Path("catalog/index.json").read_text(encoding="utf-8"))["models"]
row = next(item for item in rows if item["name"] == "exa/search")
record = json.loads(Path(row["record"]).read_text(encoding="utf-8"))
print(row["name"], record["input_schema"], record["pricing"])
```

Use `row["name"]` when calling the API. Keep the index and records on the same Git revision if you cache them. The snapshot cannot confirm live availability or pricing.

To use the same capability in an editor, [choose your MCP client](https://sandbaseai.github.io/cli/#install) and complete setup. Ask the client to inspect `exa/search` and show its required inputs and current price without starting a run.

## Check the live price from the terminal

After signing in with the [SandBase CLI](https://sandbaseai.github.io/cli/#install), use the same ID to compare the snapshot with the live schema.

```sh
sandbase discover -q "exa search" -t api -l 3
sandbase inspect exa/search
```

The discovery result pairs the model ID `exa/search` with the tool name `sandbase_exa_search`. Both work with CLI inspection. Use the model ID for the offline Python example. Neither command executes the search API.
