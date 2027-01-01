# 用 Python 离线查询 SandBase 模型参数和价格快照

[English](offline-catalog.md) · [返回中文首页](../../README.zh-CN.md)

想知道网页搜索需要哪些参数？如果只看一个例子，可以直接打开 [Exa Search 的 JSON 记录](../../catalog/models/exa/search.json)。要搜索整个目录，请先下载并解压[仓库压缩包](https://github.com/sandbaseai/sandbase/archive/refs/heads/main.zip)，或使用已有的 Git 工作区。

按平台找适用共享额度的数据接口时，运行 `python3 examples/python/import_catalog.py --search "今日头条免费接口"`，也可以直接打开[今日头条](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=今日头条免费接口)或[必应地图](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=必应地图免费API)的筛选结果。目录只显示快照中的适用资格。调用前请[查看组织剩余次数](https://sandbaseai.github.io/cli/zh/api-quota/)。

[图像、视频和音频模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=multimodal)可以用 `--type multimodal` 一起筛选，也可用 `--type image`、`--type video` 或 `--type audio` 单独查看。此分组适用于网页和离线快照，实时 CLI 搜索使用服务端分类。

用 `python3 examples/python/import_catalog.py --search "向量模型"` 查找[文本向量模型](https://sandbaseai.github.io/cli/zh/search/#embeddings)。也可以搜“语义搜索”，或用 `--search "文本向量 openai"` 限定厂商。

按能力选模型时，可以搜索 `推理`、`视觉`、`函数调用`、`结构化输出` 或 `音频输入`。用空格组合条件，结果必须同时具备这些标签，并排除待上线模型。要查看待上线模型，请搜索其完整 ID。例如，运行 `python3 examples/python/import_catalog.py --search "推理 视觉" --limit 5`，或在[网页目录查看同时支持推理和视觉的模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=推理+视觉)。

搜索[免费大模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=免费大模型)时，运行 `python3 examples/python/import_catalog.py --search "免费大模型"`。只显示以 `:free` 结尾的语言模型。单独搜索 `free` 也会匹配付费项目的描述。数据接口的共享额度请用 `free API` 查询。

## 在目录中复用 CLI 搜索命令

将 `sandbase search "网页搜索" -t api -l 3` 粘贴到[网页目录](https://sandbaseai.github.io/cli/zh/catalog/)，或在仓库根目录运行下面的命令。

```sh
python3 examples/python/import_catalog.py --search 'sandbase search -t embedding'
python3 examples/python/import_catalog.py --search 'sandbase search "网页搜索" -t api -l 3'
```

目录只解析文本，不执行命令。使用 `search` 或 `discover`，多词查询请加引号。关键词后可依次加 `-t`（api、llm、embedding）和 `-l`（1 到 100）。网页按条数显示首批结果。点击「显示更多」后，分享链接仍保留原始条数。离线搜索时可用 `--limit` 覆盖链接里的条数。目录快照的排序可能与实时搜索不同。

## 从中文关键词找到 API

在包含 `catalog/` 和 `examples/` 的仓库根目录打开终端。以下命令使用 Python 3.9 或更新版本，只读取本地文件，无需安装 SDK 或提供密钥。

```sh
python3 examples/python/import_catalog.py --search "网页搜索 exa" --limit 3
python3 examples/python/import_catalog.py --show exa/search
```

第一条命令可能同时列出 `exa/answer` 和 `exa/search`。要查看网页搜索的输入参数，选用后者。第二条命令中，星号标出必填项。

也可以把 `sandbase inspect exa/search` 或目录中的「用 CLI 查价」链接作为 `--search` 或 `--show` 的参数。脚本只提取模型 ID，保留 `:free` 后缀。使用下面的引号格式可以把整条示例命令作为一个参数传入。

```sh
python3 examples/python/import_catalog.py --search 'sandbase inspect -n exa/search -j'
```

在 Windows PowerShell 中，用单引号包住粘贴的整条命令。离线脚本只提取模型 ID，不会启动 `sandbase.cmd` 或 `npx.cmd`。

```powershell
py -3 examples/python/import_catalog.py --show 'sandbase.cmd inspect exa/search'
```

用 `--search "图像生成"` 找文生图模型，用 `--search "图片反推提示词"` 从现有图片提取提示词。视频也可分别搜索「文字生成视频」「图片生成视频」或「视频反推提示词」。

用 `speech to text` 找语音转写，用 `text to speech` 找语音合成。也可以搜索「生成图片」「图片转视频」「语音转文本」或「图生3D」。图片放大和视频放大分别限定图片与视频模型。用空格加上厂商名称即可缩小范围。

```sh
python3 examples/python/import_catalog.py --search "图片放大 topaz" --limit 3
python3 examples/python/import_catalog.py --search "speech to text" --limit 3
```

从[在线目录](https://sandbaseai.github.io/cli/zh/catalog/)复制「用 CLI 查价」链接后，也可以直接粘贴到 `--show` 后。用引号包住完整链接。脚本只从链接提取型号，不会打开网页。

```sh
python3 examples/python/import_catalog.py --show "https://sandbaseai.github.io/cli/zh/?model=exa%2Fsearch#inspect" --json
```

也可以把 GitHub 模型文档的永久链接粘贴到 `--show` 或 `--search` 后。工具只从链接提取模型 ID，读取本地目录快照中的价格和参数，不会下载旧提交。

从 GitHub 打开模型文档时，也可以直接复制地址栏中的链接，粘贴到在线目录、`--show` 或 `--search`。脚本从路径还原 ID（例如 `~3Afree` 对应 `:free`），只查询本地快照。

```sh
python3 examples/python/import_catalog.py --show "https://github.com/sandbaseai/sandbase/blob/main/docs/models/exa/search.md#pricing" --json
```

## 在本地重现网页筛选

在[中文目录](https://sandbaseai.github.io/cli/zh/catalog/)展开「生成筛选链接」，复制离线搜索命令，在仓库根目录运行。

```sh
python3 examples/python/import_catalog.py --search "https://sandbaseai.github.io/cli/zh/catalog/#filters=q=web-search&type=api"
```

保留链接两侧的引号。脚本在本地读取关键词、类型、免费筛选和价格排序，不会访问链接。分享链接未指定条数时，与网页首屏一样最多显示 15 条。普通搜索默认显示 20 条。目录日期不同可能导致结果不同。用 `--limit 50` 查看更多记录。

## 从 MCP 工具名读取完整 JSON

如果客户端显示的是 `sandbase_exa_search`，可直接用这个别名查看同一条记录。

```sh
python3 examples/python/import_catalog.py --show sandbase_exa_search --json
```

用同一个工具名检查 Python 示例。脚本只做静态检查，并显示对应的目录 ID。若工具名匹配多条记录，请改用完整 ID。

```sh
python3 -I examples/python/check_example.py sandbase_exa_search
python3 -I examples/python/check_example.py "https://github.com/sandbaseai/sandbase/blob/main/docs/models/exa/search.md#call-it" --language js
```

第二条命令从 GitHub 链接提取 ID，用 Node.js 检查本地 JavaScript 示例。也可以粘贴带引号的完整命令，如 "sandbase inspect exa/search"。脚本不会访问链接或执行粘贴的命令。

也可以把完整的 MCP 工具名或 `sandbase inspect` 命令交给 `--search` 或 `--show`。例如，[在目录查询 sandbase_bing_reverse_image](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=sandbase_bing_reverse_image) 会找到 `bing/reverse-image`。不要直接把下划线替换成斜杠。如果工具名对应多个 ID，先用 `--search` 列出候选项，再把完整 ID 传给 `--show`。

反过来，已知模型 ID 时，运行下面的命令即可得到 MCP 工具名。此例只输出一行 `sandbase_bing_reverse_image`。条目尚未上线或工具名有重名时，脚本会报错。

```sh
python3 examples/python/import_catalog.py --show bing/reverse-image --tool-name
```

用 `--show` 查看必填字段的 JSON 类型。例如 `array<object>` 表示对象数组，`Each item requires url` 表示每个对象都要提供 `url`。

快照提供限制时，命令还会列出长度、数量、数值范围和格式要求。允许值超过 6 个时，仅预览前 6 个。加上 `--json` 可查看完整列表。

网页目录和 `catalog/index.json` 的 `required_inputs` 只列出明确声明的顶层必填字段。字段缺失不代表可以空参调用。遇到条件规则时，用 `--show` 配合 `--json` 检查完整的 `input_schema`。

查看 `input_schema.required` 和 `input_schema.properties.query`。Exa Search 要求提供字符串类型的 `query`。在 `pricing` 中查看价格快照。

## 在自己的 Python 程序中读取记录

先从[目录索引](../../catalog/index.json)找到对应的 `name`，再按 `record` 读取文件。

```python
import json
from pathlib import Path

rows = json.loads(Path("catalog/index.json").read_text(encoding="utf-8"))["models"]
row = next(item for item in rows if item["name"] == "exa/search")
record = json.loads(Path(row["record"]).read_text(encoding="utf-8"))
print(row["name"], record["input_schema"], record["pricing"])
```

如果遇到 `FileNotFoundError`，先检查工作目录，再确认索引和记录来自同一次下载。为了兼容 Windows，文件名中的 `:free` 可能写成 `~3Afree`。调用 API 时请使用原始 `name`，保留 `:free`。

## 联网优先下载免费模型索引

如果只下载了 Python 示例，请完整输入 `--remote` 从 GitHub 读取目录，无需 API 密钥。使用 `--rem` 等缩写会在下载前报错。下列命令优先读取小型免费索引，文件不可用时会改读完整目录。筛选在本机执行。

```sh
python3 examples/python/import_catalog.py --remote --free-only --type llm
```

把上面列出的完整 `:free` 型号传给 `--show`，也会优先查小索引，然后下载对应的参数记录。索引找不到该型号或记录路径时，脚本会查完整目录。

```sh
python3 examples/python/import_catalog.py --remote --show deepseek/deepseek-v4.1-flash:free --json
```

## 按相同计价单位比价

[按每次调用价格查看网页搜索 API](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=web-search&type=api&sort=call)，也可以在本地排序。

```sh
python3 examples/python/import_catalog.py --search web-search --type api --price-sort call --limit 5
python3 examples/python/import_catalog.py --type llm --price-sort output --limit 5
# 向量模型按输入 token 计费
python3 examples/python/import_catalog.py --type embedding --price-sort input
```

用 `call` 比较每次调用单价，用 `input` 或 `output` 比较每百万输入或输出 token 的单价。先按单价升序排列，再应用 `--limit`。单价相同时保留原有顺序。缺少所选单价的记录会被排除，示例价格、参考估算和账户配额不参与排序。只比较输出价格无法确定整次请求的费用。

## 估算单次文本请求费用

[打开文本费用计算器](https://sandbaseai.github.io/cli/zh/text-cost/)或在本地运行以下命令。输入和输出都是 token 数。

```sh
python3 examples/python/estimate_text.py --list qwen
python3 examples/python/estimate_text.py alibaba/qwen3.7-flash --input 32000 --output 1000
python3 examples/python/estimate_text.py --compare qwen --input 32000 --output 1000
```

也可以直接粘贴模型商店链接。商店链接需要另填 token 数，估算使用本地快照。免费型号请核对输出中的 `:free` 后缀，零价估算无法确认账户资格。

```sh
python3 examples/python/estimate_text.py "https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free" --input 1000 --output 200
```

收到单个模型的估算链接后，可以用同一条链接做两件事。第一条命令只提取模型 ID，查看本地目录中的参数与价格。第二条命令按链接里的用量和本地价格复算费用。多模型比较链接请直接交给 `estimate_text.py`。

```sh
python3 examples/python/import_catalog.py --show "https://sandbaseai.github.io/cli/zh/text-cost/?model=alibaba%2Fqwen3.7-flash&input=32000&output=1000" --json
python3 examples/python/estimate_text.py "https://sandbaseai.github.io/cli/zh/text-cost/?model=alibaba%2Fqwen3.7-flash&input=32000&output=1000"
```

请核对结果中的输入和输出 token 数。`:free` 模型的零元估价只反映目录价格。调用前请确认账号的免费资格和使用限额。

也可以直接粘贴估算器复制的单个模型链接或比价链接。请用单引号包住完整链接。单个模型链接即使带有匹配的筛选词，也只计算该模型的费用。脚本只读取本地快照，若链接记录的快照时间不同，会提示你。

```sh
python3 examples/python/estimate_text.py 'https://sandbaseai.github.io/cli/zh/text-cost/?input=32000&output=1000#compare&filter=qwen'
```

用 `--compare qwen` 按整次请求的估算费用排序，去掉 `qwen` 可以比较全部受支持的模型。结果排除超过已知上下文上限的请求，并标注上限未知的模型。

不知道完整模型 ID 时，用 `--list qwen` 搜索，或用 `--list` 列出所有支持估算的型号。

脚本使用 `catalog/text-prices.json`。先按输入长度选择档位，再用该档位的输入和输出单价分别乘以 token 数，合计后除以一百万。按无缓存的纯文本计算，不含图片、单独计费的推理、缓存或账户调整。缺少报价或无法识别公式时不提供估算。

## 比较不同视频参数的价格

打开[图生视频示例](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=image-to-video)，或在仓库根目录运行以下命令。

```sh
python3 examples/python/import_catalog.py --search 图生视频 --limit 3
python3 examples/python/import_catalog.py --show alibaba/happy-horse/1.1/image-to-video --json
```

在第二条命令的输出里找到 `pricing.price_examples`，对照每组的 `params.duration`（时长）、`params.resolution`（分辨率）和 `usd`（美元）。例如，生成 3 秒的 480p 视频和生成更长、更高清的视频，费用可能不同。

| 搜索结果字段 | 如何理解价格快照 |
| --- | --- |
| `usd_from`、`usd_to` | 样例参数中的最低和最高价格。其他参数的费用可能超出这个范围。 |
| `usd_reference` | 参考估算值。请结合实际参数核对计价公式。 |
| `usd_per_call` | 每次调用的价格。 |
| `usd_per_million_tokens` | 每百万 token 的输入、输出价格，分别计费。 |

## 核对实时价格

目录快照无法确认当前价格和可用性。[安装 CLI 并登录](https://sandbaseai.github.io/cli/zh/?model=exa%2Fsearch#install)后，可以在终端运行以下命令。

```sh
sandbase discover -q "exa search" -t api -l 3
sandbase inspect exa/search --json
```

用同一个 ID `exa/search` 对照下载的记录和 [CLI 查价结果](https://sandbaseai.github.io/cli/zh/search/#inspect)。

| 核对内容 | 离线记录 | CLI JSON |
| --- | --- | --- |
| 每次调用价格 | `pricing.per_call` | `pricing.base_price` |
| 必填参数 | `input_schema.required` | `inputSchema.required` 或 `input_schema.required` |

请按当前价格估算费用。若希望使用免费次数，先[检查 Exa Search 是否适用，并查询组织剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=exa%2Fsearch)。

这两条命令不会执行网页搜索。在编辑器里也可以直接要求助手「只检查 exa/search 的必填参数和当前价格，不要发起搜索」。如果遇到免费模型请求失败，请查看[免费聊天排查指南](free-chat.zh-CN.md)。
