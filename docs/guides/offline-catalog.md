# Read a SandBase model schema offline with Python

[简体中文](offline-catalog.zh-CN.md)

To find [vision models with tool calling](https://sandbaseai.github.io/cli/catalog/#filters=q=vision+models+tool+calling), run `python3 examples/python/import_catalog.py --search "vision models tool calling" --limit 5` from the repository root. Each model must have both capability tags. These filters exclude upcoming models. Search by exact ID to check a planned listing. You can also search for `reasoning models`, `structured output`, or `audio input models`. Use [free reasoning models](https://sandbaseai.github.io/cli/catalog/#filters=q=free+reasoning+models) to restrict results to IDs ending in `:free`. Check live eligibility before calling a model.

Use `--type multimodal` to browse [image, video and audio models](https://sandbaseai.github.io/cli/catalog/#filters=type=multimodal) together, or narrow the list with `--type image`, `--type video` or `--type audio`. This grouping applies to the web and offline snapshots. Live CLI searches use server categories.

Find [text embedding models](https://sandbaseai.github.io/cli/search/#embeddings) with `python3 examples/python/import_catalog.py --search "text embeddings"`. Try `--search "semantic search"` or add a vendor with `--search "text embeddings openai"`.

From the repository root, inspect a web search API without a key or network access.

```sh
python3 examples/python/import_catalog.py --show exa/search
```

You can also pass a `sandbase inspect` command, the catalog’s **Inspect with CLI** link, or the inspection command from the [free API quota guide](https://sandbaseai.github.io/cli/api-quota/?model=baidu%2Fsearch) to `--search` or `--show`. The script extracts the ID, including any `:free` suffix. Quote the example so the shell passes it as one argument.

```sh
python3 examples/python/import_catalog.py --search 'sandbase inspect -n exa/search -j'
python3 examples/python/import_catalog.py --show 'npx -y @sandbaseai/cli@latest inspect baidu/search --json'
```

In Windows PowerShell, keep the single quotes around the pasted command. The offline script reads the model ID from `sandbase.cmd` or `npx.cmd` without running either program.

```powershell
py -3 examples/python/import_catalog.py --show 'sandbase.cmd inspect exa/search'
```

Search for `text to image` to generate images, or `image to prompt` to describe a picture as a prompt. For video, use `text to video`, `image to video` or `video to prompt`.

Use `speech to text` for transcription and `text to speech` for spoken audio. Chinese task searches also work offline. Try 生成图片 (generate images), 图片转视频 (image to video) or 语音转文本 (transcription). 图片放大 limits upscaling to images and 视频放大 to video. Add a vendor after a space.

```sh
python3 examples/python/import_catalog.py --search "图片放大 topaz" --limit 3
python3 examples/python/import_catalog.py --search "speech to text" --limit 3
```

To see parameter types, examples and pricing together, use the MCP tool name from the client guide. This prints one JSON document with no extra summary lines.

```sh
python3 examples/python/import_catalog.py --show sandbase_exa_search --json
```

Check the Python example locally with the same tool name. The checker prints the matching catalog ID without running the example. If the name matches multiple records, use the exact ID.

```sh
python3 -I examples/python/check_example.py sandbase_exa_search
python3 -I examples/python/check_example.py "https://github.com/sandbaseai/sandbase/blob/main/docs/models/exa/search.md#call-it" --language js
```

The second command uses Node.js to check the local JavaScript example for the linked ID. You can also paste a quoted command such as "sandbase inspect exa/search". The checker never fetches the link or runs the pasted command.

Pass an MCP tool name or a complete `sandbase inspect` command to `--search` or `--show`. For example, [look up sandbase_bing_reverse_image](https://sandbaseai.github.io/cli/catalog/#filters=q=sandbase_bing_reverse_image) to find `bing/reverse-image`. Underscores can represent different punctuation. If several IDs match, list them with `--search` and pass the exact ID to `--show`.

To get the MCP tool name from a model ID, use the command below. It prints just `sandbase_bing_reverse_image` for this example. Upcoming or ambiguous entries return an error instead of a tool name.

```sh
python3 examples/python/import_catalog.py --show bing/reverse-image --tool-name
```

Search for [data APIs with a shared daily allowance](https://sandbaseai.github.io/cli/catalog/#filters=q=free+API) with `python3 examples/python/import_catalog.py --search "free API"`. Put the platform before or after the phrase. For example, [TikTok free API](https://sandbaseai.github.io/cli/catalog/#filters=q=TikTok+free+API) and `free API TikTok` select the same entries. Try `抖音免费API` for Douyin or `B站 免费 API` for Bilibili. The snapshot records eligibility only. Check the current terms and remaining calls before use. The separate `--free-only` filter matches IDs ending in `:free`.

Use `--show` to see JSON types. For example, `array<object>` with `Each item requires url` means each entry must be an object with a `url` field.

When available, the command also shows lengths, counts, numeric bounds and formats. For more than six allowed values, it previews the first six. Add `--json` to read the complete list.

The browser catalog and `required_inputs` in `catalog/index.json` show explicitly required top-level fields. A missing list does not mean an empty request is valid. Inspect the full `input_schema` with `--show` and `--json` for conditional rules.

Look for `input_schema.required` and `input_schema.properties.query`. For Exa Search, `query` is a required string. Check `pricing` for the snapshot price. Reading the record never executes the search.

You can also copy an “Inspect with CLI” link from the [catalog](https://sandbaseai.github.io/cli/catalog/) and paste it in quotes after `--show`. The script reads the model ID without opening the link.

```sh
python3 examples/python/import_catalog.py --show "https://sandbaseai.github.io/cli/?model=exa%2Fsearch#inspect" --json
```

You can also paste a GitHub model page permalink after `--show` or `--search`. The tool extracts the model ID and reads pricing and parameters from your local catalog snapshot. It does not download the linked commit.

When reading a model page on GitHub, paste its address into the online catalog, `--show` or `--search`. The script decodes the ID from the path (including `~3Afree` for `:free`) and looks it up in the local snapshot.

```sh
python3 examples/python/import_catalog.py --show "https://github.com/sandbaseai/sandbase/blob/main/docs/models/exa/search.md#pricing" --json
```

To find [free LLMs](https://sandbaseai.github.io/cli/catalog/#filters=q=free+LLMs), run `python3 examples/python/import_catalog.py --search "free LLMs"`. This returns only language model IDs ending in `:free`. Searching for `free` alone also matches descriptions of paid services. Use `free API` for data APIs with a shared allowance.

## Reuse a CLI search in the catalog

Paste `sandbase search "web search" -t api -l 3` into the [browser catalog](https://sandbaseai.github.io/cli/catalog/) or run this from the repository root.

```sh
python3 examples/python/import_catalog.py --search 'sandbase search -t embedding'
python3 examples/python/import_catalog.py --search 'sandbase search "web search" -t api -l 3'
```

The catalog reads the text without executing it. Use `search` or `discover`, quote multiword queries and optionally append `-t` (api, llm or embedding) followed by `-l` (1–100). The browser uses the limit for the first page. Shared links retain this limit even after you click Show more. Pass `--limit` in Python to override it. Snapshot rankings can differ from live search.

## Repeat a shared search offline

Open **Create filter link** in the [browser catalog](https://sandbaseai.github.io/cli/catalog/) and copy the offline search command. Run it from the repository root.

```sh
python3 examples/python/import_catalog.py --search "https://sandbaseai.github.io/cli/catalog/#filters=q=web-search&type=api"
```

Keep the quotes around the link. Python reads the keywords, type, free filter and price sort locally without visiting the URL. Shared links show the first 15 results unless the link specifies a different limit. Plain searches default to 20. Results may differ across snapshot dates. Add `--limit 50` to see more rows.

## Read a record in your own Python code

To locate a record, look up the exact API ID in [the index](../../catalog/index.json). Resolve its `record` path from the repository root. For example, a model ID ending in `:free` can have a filename ending in `~3Afree.json` so that Windows can check it out.

```python
import json
from pathlib import Path

rows = json.loads(Path("catalog/index.json").read_text(encoding="utf-8"))["models"]
row = next(item for item in rows if item["name"] == "exa/search")
record = json.loads(Path(row["record"]).read_text(encoding="utf-8"))
print(row["name"], record["input_schema"], record["pricing"])
```

Use `row["name"]` when calling the API. Keep the index and records on the same Git revision if you cache them. The snapshot cannot confirm live availability or pricing.

To use the same capability in an editor, [choose your MCP client](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#install) and complete setup. Ask the client to inspect `exa/search` and show its required inputs and current price without starting a run.

## Fetch the smaller free model index

If you downloaded only the Python script, spell out `--remote` to read from GitHub. Abbreviations such as `--rem` stop before any download. No API key is needed. This search tries the small free index first and falls back to the full catalog if needed. Filtering runs locally.

```sh
python3 examples/python/import_catalog.py --remote --free-only --type llm
```

Pass an exact `:free` ID from the listing to `--show` to fetch its schema via the small index. The script checks the full catalog if the ID or record path is missing.

```sh
python3 examples/python/import_catalog.py --remote --show deepseek/deepseek-v4.1-flash:free --json
```

## Estimate the cost of a text request

[Open the text cost calculator](https://sandbaseai.github.io/cli/text-cost/) or run this command locally. Both counts are in tokens.

```sh
python3 examples/python/estimate_text.py --list qwen
python3 examples/python/estimate_text.py alibaba/qwen3.7-flash --input 32000 --output 1000
python3 examples/python/estimate_text.py --compare qwen --input 32000 --output 1000
```

You can also paste a model store link. Supply the token counts separately. Prices come from the local snapshot. For free models, check the `:free` suffix in the output. A zero estimate does not confirm account eligibility.

```sh
python3 examples/python/estimate_text.py "https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free" --input 1000 --output 200
```

Use a shared single-model estimate in two ways. The first command extracts only the ID and shows the local catalog record. The second recalculates the estimate using the linked token counts and local prices. For a comparison link, go straight to `estimate_text.py`.

```sh
python3 examples/python/import_catalog.py --show "https://sandbaseai.github.io/cli/text-cost/?model=alibaba%2Fqwen3.7-flash&input=32000&output=1000" --json
python3 examples/python/estimate_text.py "https://sandbaseai.github.io/cli/text-cost/?model=alibaba%2Fqwen3.7-flash&input=32000&output=1000"
```

Check the input and output token counts in the result. For `:free` models, a zero estimate reflects catalog prices only. Verify account eligibility and usage limits before calling.

You can also paste an estimate or comparison link from the calculator. Quote the entire link. A model link with a matching filter still estimates only that model. Python reads the local snapshot and warns if the link specifies a different snapshot date.

```sh
python3 examples/python/estimate_text.py 'https://sandbaseai.github.io/cli/text-cost/?input=32000&output=1000#compare&filter=qwen'
```

Use `--compare qwen` to rank models by estimated cost per request. Omit `qwen` to compare all supported models. The list excludes requests over known context limits and flags unknown limits.

Find an exact ID with `--list qwen`, or use `--list` alone for every supported model.

The script uses `catalog/text-prices.json`. Input length selects the tier for the whole request. Multiply each token count by its corresponding rate, add both costs and divide by one million. This uncached text estimate excludes images, separately priced reasoning, caching and account adjustments. Unknown prices and unsupported formulas are omitted.

## Compare prices in the same unit

[Browse web search APIs by price per call](https://sandbaseai.github.io/cli/catalog/#filters=q=web-search&type=api&sort=call) or sort the local snapshot.

```sh
python3 examples/python/import_catalog.py --search web-search --type api --price-sort call --limit 5
python3 examples/python/import_catalog.py --type llm --price-sort output --limit 5
# Compare embedding models by input token price
python3 examples/python/import_catalog.py --type embedding --price-sort input
```

Use `call` for USD per call, or `input` or `output` for USD per million tokens in that direction. Sorting runs before `--limit` and keeps the original order for ties. Rows missing that unit price are excluded. Examples, estimates and account quotas do not affect the order. Output price alone cannot predict total request cost.

## Compare prices for different video settings

Open [image-to-video examples](https://sandbaseai.github.io/cli/catalog/#filters=q=image-to-video) or run these commands from the repository root.

```sh
python3 examples/python/import_catalog.py --search image-to-video --limit 3
python3 examples/python/import_catalog.py --show alibaba/happy-horse/1.1/image-to-video --json
```

In the second result, find `pricing.price_examples`. Compare `params.duration`, `params.resolution` and `usd` together. A three-second clip at 480p and a longer clip at a higher resolution can cost different amounts.

| Search result field | How to read the snapshot |
| --- | --- |
| `usd_from`, `usd_to` | Lowest and highest prices among the example inputs. Other settings can fall outside this range. |
| `usd_reference` | A reference estimate. Check the pricing formula for your inputs. |
| `usd_per_call` | Price for one call. |
| `usd_per_million_tokens` | Separate input and output prices per million tokens. |

## Check the live price from the terminal

After signing in with the [SandBase CLI](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#install), use the same ID to compare the snapshot with the live schema.

```sh
sandbase discover -q "exa search" -t api -l 3
sandbase inspect exa/search --json
```

Compare the same fields for `exa/search` in the [CLI inspection result](https://sandbaseai.github.io/cli/search/#inspect) and the downloaded record.

| What to check | Offline record | CLI JSON |
| --- | --- | --- |
| Price per call | `pricing.per_call` | `pricing.base_price` |
| Required inputs | `input_schema.required` | `inputSchema.required` or `input_schema.required` |

Use the current rate for budgeting. [Check Exa Search eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=exa%2Fsearch) before counting a request as free.

The discovery result pairs the model ID `exa/search` with the tool name `sandbase_exa_search`. Both work with CLI inspection. Neither command executes the search API.
