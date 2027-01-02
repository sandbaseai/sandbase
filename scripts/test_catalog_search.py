"""Run the public CLI against a small offline catalog."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CatalogSearchTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.script = root / "examples/python/import_catalog.py"
        self.script.parent.mkdir(parents=True)
        self.script.write_bytes((Path(__file__).resolve().parents[1] / "examples/python/import_catalog.py").read_bytes())
        rows = [
            dict(name="demo/tool", display_name="Demo", description="Exa Search alternative"),
            dict(name="exa/search", display_name="Exa Search", description="Neural queries"),
        ]
        for row in rows:
            row.update(type="api", tags=["web"], vendor="Example", price={}, record="missing.json")
        (root / "catalog").mkdir()
        (root / "catalog/index.json").write_text(json.dumps(dict(models=rows, count=2, generated_at="test")), encoding="utf-8")

    def invoke(self, *args):
        return subprocess.run([sys.executable, str(self.script), *args], text=True, capture_output=True, encoding="utf-8")

    def test_archive_and_utf8_bom(self):
        path = self.script.parents[2] / "catalog/index.json"
        path.write_bytes(b"\xef\xbb\xbf" + path.read_bytes())
        self.assertIn("exa/search", self.invoke("--search", "exa").stdout)
        path.write_bytes(b"PK\x03\x04")
        self.assertIn("Extract the ZIP", self.invoke("--search", "exa").stderr)

    def test_wrong_index_explains_recovery_without_traceback(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        row = data["models"][0]
        for bad, reason in [(row, "single model"), (dict(data, scope="free"), "free subset"),
                            (dict(data, count=3), "incomplete"), (dict(data, models=[row, row]), "Duplicate"),
                            (dict(data, models=[row, None]), "Invalid model")]:
            path.write_text(json.dumps(bad), encoding="utf-8")
            result = self.invoke("--search", "exa")
            self.assertEqual(result.returncode, 2)
            self.assertIn(reason, result.stderr)
            self.assertIn("catalog/index.json", result.stderr)
            self.assertNotIn("Traceback", result.stderr)

    def test_github_headings_keep_duplicate_names_and_respect_availability(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"] += [dict(data["models"][1], name="demo/alternative", display_name="Exa Search API"),
                           dict(data["models"][1], name="demo/planned", status="coming_soon")]
        data["count"] = len(data["models"])
        path.write_text(json.dumps(data), encoding="utf-8")
        heading = "# Exa Search API: pricing, parameters and code examples"
        result = self.invoke("--search", heading).stdout
        self.assertIn("exa/search", result)
        self.assertIn("demo/alternative", result)
        specific = self.invoke("--search", heading.replace("API:", "API (demo/alternative):")).stdout
        self.assertIn("demo/alternative", specific)
        self.assertNotIn("exa/search", specific)
        self.assertNotIn("demo/planned", result)
        self.assertNotIn("demo/tool", result)
        self.assertNotIn("exa/search", self.invoke("--search", heading, "--type", "image").stdout)
        self.assertIn("demo/planned", self.invoke("--search", "Exa Search API: availability").stdout)

    def test_task_list_is_complete_and_needs_no_catalog(self):
        import runpy

        (self.script.parents[2] / "catalog/index.json").unlink()
        help_text = self.invoke("--help").stdout
        self.assertIn("--list-tasks", help_text)
        self.assertIn("--show exa/search --json", help_text)
        self.assertNotIn("必应反向搜图", help_text)
        result = self.invoke("--list-tasks")
        self.assertEqual(result.returncode, 0, result.stderr)
        groups = dict(line.split("  →  ") for line in result.stdout.splitlines()[1:])
        aliases = runpy.run_path(str(self.script))["TASK_ALIASES"]
        self.assertEqual({word: key for key, words in groups.items() for word in words.split(", ")}, aliases)
        self.assertEqual(self.invoke("--list-tasks", "--remote").returncode, 2)

    def test_remote_requires_full_flag_before_any_network_access(self):
        import io
        import runpy
        from unittest.mock import patch

        main = runpy.run_path(str(self.script))["main"]
        for flag in ("--r", "--rem", "--remot"):
            with patch.object(sys, "argv", [str(self.script), flag]), patch("urllib.request.urlopen") as fetch, \
                    patch("sys.stderr", new_callable=io.StringIO) as error:
                with self.assertRaises(SystemExit) as stopped:
                    main()
                self.assertEqual(stopped.exception.code, 2)
                self.assertIn("--remote", error.getvalue())
                fetch.assert_not_called()

    def test_invalid_arguments_explain_the_relevant_option(self):
        for args, hint in [
            (["--show"], "--show exa/search"),
            (["--search"], '--search "web search"'),
            (["--type"], "--type api"),
            (["--limit", "bad"], "--limit 5"),
            (["--price-sort", "bad"], "--price-sort call"),
            (["--json", "--tool-name"], "Choose one output flag"),
            (["--tool-name", "--json"], "Choose one output flag"),
            (["--remote=bad"], "--remote without a value"),
            (["--free-only=bad"], "--free-only without a value"),
        ]:
            with self.subTest(args=args):
                result = self.invoke(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn(hint, result.stderr.split("error: ")[-1])
                self.assertFalse(result.stdout)

    def test_bad_options_and_missing_models_do_not_echo_input(self):
        for flag in ("--show", "--key", "--price-sort", "--limit"):
            result = self.invoke(flag, "synthetic-private-value")
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("synthetic-private-value", result.stdout + result.stderr)

    def test_embedding_tasks(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(type="embedding", name="demo/vector")
        data["models"][1].update(type="audio", name="demo/audio-embeddings", tags=["embedding"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("文本向量", "向量模型", "语义搜索", "text embeddings", "semantic search", "demo embedding models"):
            result = self.invoke("--search", query)
            self.assertIn("demo/vector", result.stdout)
            self.assertNotIn("demo/audio-embeddings", result.stdout)

        data["models"][1].update(type="embedding", name="other/vector", description="demo-compatible")
        path.write_text(json.dumps(data), encoding="utf-8")
        result = self.invoke("--search", "文本向量 demo")
        self.assertIn("demo/vector", result.stdout)
        self.assertNotIn("other/vector", result.stdout)

    def test_wechat_channels(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0]["name"] = "wechat-channels/v2/video-detail"
        path.write_text(json.dumps(data), encoding="utf-8")
        for term in ("微信视频号", "视频号详情"):
            result = self.invoke("--search", term)
            self.assertIn("wechat-channels/v2/video-detail", result.stdout)
            self.assertNotIn("exa/search", result.stdout)

    def test_chinese_image_search(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0]["name"] = "bing/reverse-image"
        data["models"][1]["name"] = "google/lens"
        path.write_text(json.dumps(data), encoding="utf-8")
        for term, expected in [("必应 以图搜图", "bing/reverse-image"), ("谷歌识图", "google/lens"),
                               ("Bing以图搜图", "bing/reverse-image"),
                               ("必应视觉搜索", "bing/reverse-image"),
                               ("Google 识图", "google/lens"),
                               ("谷歌视觉搜索", "google/lens"),
                               ("必应反向图片搜索", "bing/reverse-image"), ("谷歌反向图像搜索", "google/lens")]:
            result = self.invoke("--search", term)
            self.assertIn(expected, result.stdout)
            self.assertIn("1 of 2", result.stdout)

    def test_place_reviews_and_shopping_queries(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"] = [dict(data["models"][0], name=name,
                               tags=["maps"] if name.startswith("google-maps/") else ["ecommerce"]) for name in (
            "google-maps/reviews", "google-maps/reviews-profile", "amazon/search", "amazon/product", "channel3/search",
            "amazon/reviews", "etsy/reviews", "amazon-de/reviews", "amazon/search-products")]
        data["count"] = len(data["models"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for term, ids in [("谷歌地图 评论", ["google-maps/reviews"]), ("地图评价", ["google-maps/reviews"]),
                          ("商品搜索", ["amazon/search", "channel3/search", "amazon/search-products"]),
                          ("亚马逊商品搜索", ["amazon/search", "amazon/search-products"]),
                          ("亚马逊 商品详情", ["amazon/product"]), ("亚马逊评论", ["amazon/reviews"]),
                          ("商品评论", ["amazon/reviews", "amazon-de/reviews"]), ("跨平台商品搜索", ["channel3/search"])]:
            result = self.invoke("--search", term)
            self.assertEqual([line.split()[0] for line in result.stdout.splitlines()[1:]], ids, term)

    def test_read_pages_and_ask_questions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, name in zip(data["models"], ("exa/contents", "exa/answer")):
            row["name"] = name
        path.write_text(json.dumps(data), encoding="utf-8")
        for term, expected in [("网页全文", "exa/contents"), ("网页 内容提取", "exa/contents"), ("联网问答", "exa/answer")]:
            result = self.invoke("--search", term)
            self.assertEqual([line.split()[0] for line in result.stdout.splitlines()[1:]], [expected])

    def test_exa_is_not_exact(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0]["description"] = "Web search by exact phrase"
        path.write_text(json.dumps(data), encoding="utf-8")
        result = self.invoke("--search", "web search exa")
        self.assertIn("exa/search", result.stdout)
        self.assertNotIn("demo/tool", result.stdout)

    def test_search_command_paste(self):
        for value in ('sandbase.cmd search "Exa Search" -t api -l 1',
                      'npx.cmd -y @sandbaseai/cli@latest discover "Exa Search" -t api -l 1',
                      'sandbase search "Exa Search" -t api -l 1', 'npx -y @sandbaseai/cli@latest discover -q "Exa Search" --type api --limit 1 -j'):
            result = self.invoke("--search", value)
            self.assertEqual(result.returncode, 0)
            flags = ["--json"] if value.endswith(" -j") else []
            self.assertEqual(result.stdout, self.invoke("--search", "Exa Search", "--type", "api", "--limit", "1", *flags).stdout)
            self.assertIn("exa/search", result.stdout)
            self.assertEqual(self.invoke("--search", value, "--type", "llm").returncode, 2)
        for value in ('sandbase search "exa" && echo private', 'sandbase search --unknown private'):
            result = self.invoke("--search", value)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("private", result.stderr)

    def test_media_filters(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        media = ["audio", "image", "video"]
        for kind in media:
            data["models"].append(dict(data["models"][0], type=kind, name="media/" + kind, tags=["upscaling"]))
        data["count"] = len(data["models"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for kind in ["multimodal", *media]:
            command = self.invoke("--search", "sandbase discover --type=" + kind)
            self.assertEqual(command.returncode, 0, command.stderr)
            link = "https://sandbaseai.github.io/cli/zh/catalog/#filters=type=" + kind
            self.assertEqual(self.invoke("--search", link).stdout, command.stdout)
            self.assertEqual([line.split()[0] for line in command.stdout.splitlines()[1:]],
                             ["media/" + name for name in (media if kind == "multimodal" else [kind])])
        for term, kind in [("image super resolution", "image"), ("video super-resolution", "video"),
                           ("图片超分", "image"), ("图像放大", "image"), ("视频超分辨率", "video")]:
            self.assertEqual(self.invoke("--search", term).stdout, self.invoke("--type", kind).stdout)
        self.assertEqual(self.invoke("--search", "图片放大", "--type", "multimodal").stdout,
                         self.invoke("--type", "image").stdout)
        self.assertIn("requires --type llm", self.invoke("--search", "推理", "--type", "multimodal").stderr)

    def test_search_json_preserves_limits_order_and_diagnostics(self):
        direct = self.invoke("--search", "Exa Search", "--json", "--limit", "1")
        pasted = self.invoke("--search", 'sandbase search "Exa Search" -l 1 --json')
        self.assertEqual(pasted.stdout, direct.stdout)
        page = json.loads(direct.stdout)
        self.assertEqual((page["generated_at"], page["matched"], page["count"]), ("test", 2, 1))
        self.assertEqual([row["name"] for row in page["models"]], ["exa/search"])
        empty = self.invoke("--search", "unmatched", "--json")
        self.assertEqual(set(page), {"generated_at", "matched", "count", "models"})
        missing = json.loads(empty.stdout)
        self.assertEqual(missing["models"], [])
        self.assertEqual(missing["suggested_ids"], [])
        self.assertIn(missing["hint"], empty.stderr)
        self.assertNotIn("unmatched", empty.stdout)
        self.assertIn("No matches", empty.stderr)
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(status="coming_soon", price={"usd_per_call": 0})
        data["models"][1]["price"] = {"free_quota": True, "usd_per_call": 0.02}
        path.write_text(json.dumps(data), encoding="utf-8")
        upcoming = json.loads(self.invoke("--type", "api", "--json").stdout)["models"][0]
        self.assertEqual(upcoming["status"], "coming_soon")
        self.assertNotIn("price", upcoming)
        quota = self.invoke("--search", "免费 API", "--json")
        self.assertEqual(json.loads(quota.stdout)["models"][0]["price"], data["models"][1]["price"])
        self.assertIn("Extra calls may be billed", quota.stderr)

    def test_quota_and_price_filters_ignore_upcoming_apis(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row in data["models"]:
            row["price"] = {"model": "per_call", "free_quota": True, "usd_per_call": 0.01}
        for marker in ({"status": "coming_soon"}, {"tags": ["coming-soon"]}):
            data["models"][0].pop("status", None)
            data["models"][0].update(marker)
            path.write_text(json.dumps(data), encoding="utf-8")
            for args in (["--search", "free API"], ["--search", "免费接口"], ["--price-sort", "call"]):
                result = self.invoke(*args, "--json")
                self.assertEqual([row["name"] for row in json.loads(result.stdout)["models"]], ["exa/search"])
            result = self.invoke("--search", "demo/tool", "--price-sort", "call", "--json")
            self.assertIn("not available yet", json.loads(result.stdout)["hint"])
            self.assertIn("Remove --price-sort", result.stderr)

    def test_type_only_search_paste(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0]["type"] = "embedding"
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("npx --registry=https://registry.npmjs.org -y @sandbaseai/cli@latest search -t embedding",
                      "sandbase.cmd discover --type=embedding -j", "sandbase search -tembedding --limit=1"):
            result = self.invoke("--search", query)
            self.assertEqual(result.returncode, 0, result.stderr)
            flags = ["--json"] if "-j" in query else []
            self.assertEqual(result.stdout, self.invoke("--type", "embedding", *flags).stdout)
        for args in ("--json", "-l 1", "-t api --type=embedding", "--type=unknown", "-t api && echo private"):
            self.assertEqual(self.invoke("--search", "sandbase search " + args).returncode, 2)
        self.assertEqual(self.invoke("--search", "sandbase search -t embedding", "--type", "api").returncode, 2)

    def test_plain_platform_names_prioritize_owners_over_mentions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for term, vendor in [("谷歌", "Google"), ("亚马逊", "Amazon"), ("必应", "Bing"), ("苹果商店", "App Store")]:
            data["models"][0]["tags"] = [vendor.lower()]
            data["models"][1]["vendor"] = vendor
            path.write_text(json.dumps(data), encoding="utf-8")
            exact = self.invoke("--search", term).stdout
            self.assertIn("exa/search", exact)
            self.assertNotIn("demo/tool", exact)
            broad = self.invoke("--search", vendor).stdout
            self.assertLess(broad.index("exa/search"), broad.index("demo/tool"))

    def test_exact_platform_search(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, vendor in zip(data["models"], ["App store", "App Store"]):
            row["vendor"] = vendor
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ('platform:"App Store"', 'platform:"App Store" search',
                      "https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22App%20Store%22"):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout)
            self.assertNotIn("demo/tool", result.stdout)

        result = self.invoke("--search", 'platform:"App Store"', "--json")
        page = json.loads(result.stdout)
        self.assertEqual(page["platform_alternatives"], {"App store": 1})
        self.assertEqual(page["matched"], 1)
        self.assertIn('platform:"App store"', result.stderr)
        filtered = self.invoke("--search", 'platform:"App Store" exa/search', "--json")
        self.assertNotIn("platform_alternatives", json.loads(filtered.stdout))
        other = self.invoke("--search", 'platform:"App Store" demo/tool', "--json")
        self.assertIn('platform:"App store"', json.loads(other.stdout)["hint"])
        self.assertEqual(json.loads(other.stdout)["matched"], 0)
        self.assertEqual(json.loads(other.stdout)["platform_alternatives"], {"App store": 1})
        ambiguous = self.invoke("--search", 'platform:"APP STORE" search')
        self.assertIn('platform:"App Store"', ambiguous.stderr)
        self.assertIn('platform:"App store"', ambiguous.stderr)
        self.assertIn("0 of 2", ambiguous.stdout)
        data["models"][0]["vendor"] = "Other"
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ('platform:"app   STORE"', 'platform:"苹果商店" search'):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout)
            self.assertNotIn("demo/tool", result.stdout)

    def test_registry_and_vendor_paste(self):
        command = 'npx --registry=https://registry.npmjs.org -y @sandbaseai/cli@latest search "Exa Search" -t api --vendor exa -l 3'
        for query in (command, command + " --client=claude-code",
                      "sandbase discover \\\n  --vendor exa ^\r\n -t api",
                      'sandbase discover --client codex -q "Exa Search" --vendor exa --json',
                      "Exa Search vendor:exa", "sandbase discover --vendor exa --json",
                      'sandbase search --vendor exa -j -l 3 -t api -q "Exa Search"'):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout)
            self.assertNotIn("demo/tool", result.stdout)
        for invalid in ("exa --client codex --client=cursor", "--client codex", "exa --client",
                        "exa --client=bad/name", "--vendor exa --vendor demo", "exa -l 1 --limit 2", "-q exa extra", "--vendor", "exa --unknown"):
            self.assertEqual(self.invoke("--search", "sandbase search " + invalid).returncode, 2)
        self.assertEqual(self.invoke("--search", command.replace("exa -l", "exa;echo -l")).returncode, 2)

    def test_pasted_python_filters_preserve_scope(self):
        prefix = "py -3 examples/python/import_catalog.py "
        for flags in (["--type", "llm", "--free-only", "--limit", "1", "--price-sort", "input"],
                      ["--search", "web-search", "--type", "api", "--price-sort", "call", "--limit", "5"]):
            expected = self.invoke(*flags, "--json")
            actual = self.invoke("--search", prefix + " ".join(flags) + " --json")
            self.assertEqual(actual.returncode, 0)
            self.assertEqual(json.loads(actual.stdout), json.loads(expected.stdout))
        for invalid in ("--type api --type llm", "--free-only --remote", "--limit 2", "--free-only --limit 0",
                        "--type api --price-sort cost", "--type all", "--json", "--free-only --free-only"):
            self.assertEqual(self.invoke("--search", prefix + invalid).returncode, 2, invalid)

    def test_readme_search_commands(self):
        for launcher in ("python3", "py -3"):
            cmd = f'{launcher} examples/python/import_catalog.py --search "web search exa" --limit 3'
            for args in ("--search 免费模型", "--free-only"):
                free = self.invoke("--search", f"{launcher} examples/python/import_catalog.py {args}")
                self.assertEqual(free.stdout, self.invoke("--free-only").stdout)
            expected = self.invoke("--search", "web search exa", "--limit", "3")
            self.assertEqual(self.invoke("--search", cmd).stdout, expected.stdout)
            for suffix in (" --remote", " && echo secret", " --limit 4"):
                self.assertEqual(self.invoke("--search", cmd + suffix).returncode, 2)

    def test_sdk_example_paste(self):
        (self.script.parents[2] / "missing.json").write_text(json.dumps({"name": "exa/search"}), encoding="utf-8")
        command = "py -3 -I examples/python/check_example.py exa/search --language go"
        link = "https://sandbaseai.github.io/cli/zh/sdk-offline/?lang=js&model=exa%2Fsearch&python=py#examples"
        for option in ("--search", "--show"):
            for value in (command, command.replace("exa/search", "sandbase_exa_search"), link,
                          "python3 -I examples/python/check_example.py exa/search"):
                self.assertIn("exa/search", self.invoke(option, value).stdout)
            for value in (command + " && echo private", link.replace("lang=js", "lang=js&lang=go")):
                result = self.invoke(option, value)
                self.assertEqual(result.returncode, 2)
                self.assertNotIn("private", result.stderr)

    def test_offline_command_paste(self):
        (self.script.parents[2] / "missing.json").write_text(json.dumps({"name": "exa/search"}), encoding="utf-8")
        for launcher in ("python3", "py -3"):
            for name in ("exa/search", "sandbase_exa_search"):
                command = f"{launcher} examples/python/import_catalog.py --show {name} --json"
                self.assertIn("exa/search", self.invoke("--search", command).stdout)
                self.assertIn("exa/search", self.invoke("--search", command.removesuffix(" --json")).stdout)
                result = self.invoke("--show", command, "--json")
                self.assertEqual(json.loads(result.stdout)["name"], "exa/search")
            for option in ("--search", "--show"):
                result = self.invoke(option, command + " && echo secret")
                self.assertEqual(result.returncode, 2)
                self.assertIn("Paste only", result.stderr)
                self.assertNotIn("secret", result.stderr)

    def test_inspection_paste(self):
        for value in ("docs/models/exa/search.md", "catalog/models/exa/search.json",
                      "./docs/models/exa/search.md", "catalog\\models\\exa\\search.json",
                      "https://sandbaseai.github.io/cli/zh/text-cost/?model=exa%2Fsearch&input=1000&output=0&lang=go#filter=exa&catalog=2026-12-28T00%3A45%3A04Z",
                      "https://github.com/sandbaseai/sandbase/blob/58410f894685e208cc0464e8b2973499026e33f4/docs/models/exa/search.md#pricing",
                      "https://github.com/sandbaseai/sandbase/blob/main/catalog/models/exa/search.json#L1",
                      "https://raw.githubusercontent.com/sandbaseai/sandbase/refs/heads/main/catalog/models/exa/search.json#L1",
                      "https://github.com/sandbaseai/sandbase/blob/main/docs/models/exa/search.md#pricing",
                      "npx --registry=https://registry.npmjs.org -y @sandbaseai/cli@latest inspect exa/search --json",
                      "npx -y @sandbaseai/cli@latest inspect exa/search --json",
                      "https://sandbaseai.github.io/cli/api-quota/?model=exa%2Fsearch",
                      "sandbase inspect `\r\n  exa/search --json",
                      "sandbase inspect exa/search --client codex",
                      "sandbase.cmd inspect --client=claude-code --name exa/search -j",
                      "sandbase.cmd inspect --name exa/search -j",
                      'sandbase inspect -n "exa/search" -j',
                      "sandbase.cmd inspect --json --name='exa/search'",
                      "npx -y @sandbaseai/cli@latest inspect -j -nexa/search",
                      "npx.cmd --registry=https://registry.npmjs.org -y @sandbaseai/cli@latest inspect exa/search",
                      "https://sandbaseai.github.io/cli/zh/?shell=cmd&client=codex&model=exa%2Fsearch&python=py#inspect",
                      "sandbase inspect exa/search", "sandbase inspect --name exa/search --json",
                      "https://sandbaseai.github.io/cli/?model=exa%2Fsearch&input=12345&output=0#inspect",
                      "https://sandbaseai.github.io/cli/?model=exa%2Fsearch#preview",
                      "https://sandbaseai.github.io/cli/zh/?model=exa%2Fsearch&client=codex&python=py&shell=cmd#preview",
                      "https://sandbaseai.github.io/cli/zh/?model=exa%2Fsearch#inspect"):
            for option in ("--search", "--show"):
                self.assertEqual(self.invoke(option, value).stdout, self.invoke(option, "exa/search").stdout)
        for suffix in ("&& echo test", "--client codex && echo test", "--client codex --client cursor", "--client"):
            self.assertNotIn("exa/search", self.invoke("--search", "sandbase inspect exa/search " + suffix).stdout)
        self.assertEqual(self.invoke("--search", "https://other.example/cli/?model=exa/search").returncode, 2)

    def test_agent_setup_references(self):
        root = self.script.parents[2]
        index = root / "catalog/index.json"
        data = json.loads(index.read_text(encoding="utf-8"))
        data["models"][0].update(name="demo/chat:free", type="llm")
        index.write_text(json.dumps(data), encoding="utf-8")
        (root / "missing.json").write_text(json.dumps({"name": "demo/chat:free"}), encoding="utf-8")
        for option in ("--show", "--search"):
            expected = self.invoke(option, "demo/chat:free")
            self.assertTrue(expected.stdout)
            for value in ("sandbase llm --model demo/chat:free",
                          "npx -y @sandbaseai/cli@latest llm opencode --model demo/chat:free --dry-run",
                          "npx.cmd -y @sandbaseai/cli@latest llm claude --model demo/chat:free \x60\r\n --dry-run"):
                self.assertEqual(self.invoke(option, value).stdout, expected.stdout)
            for suffix in ("", " --dry-run --test", " --model demo/tool --dry-run",
                           " --dry-run\nprivate-input", " --dry-run; echo private-input"):
                result = self.invoke(option, "sandbase llm opencode --model demo/chat:free" + suffix)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertNotIn("private-input", result.stderr)

    def test_skip_ambiguous_estimates(self):
        base = "https://sandbaseai.github.io/cli/text-cost/?model=exa%2Fsearch&input=1000&output=0"
        for suffix in ("&lang=invalid", "&lang=go&lang=js", "#compare", "#filter=exa&compare", "&model=demo/chat", "&input=2"):
            for option in ("--show", "--search"):
                result = self.invoke(option, base + suffix)
                self.assertEqual(result.returncode, 2)
                if "compare" in suffix:
                    self.assertIn("examples/python/estimate_text.py", result.stderr)
                    self.assertNotIn(base, result.stderr)

    def test_free_guide_lookup(self):
        import runpy
        lookup = runpy.run_path(str(self.script))["inspection_query"]
        for locale in ("", "zh/"):
            link = f"https://sandbaseai.github.io/cli/{locale}free-models/?model=demo%2Fchat%3Afree&lang=go"
            for section in ("", "#http-401", "#http-402", "#http-429", "#http-503", "#trace-reader", "#reply"):
                self.assertEqual(lookup(link + section), "demo/chat:free")
            for invalid in (link.replace("%3Afree", ""), link.replace("%3Afree", "%3Afree-preview"),
                            link + "&model=demo/paid", link + "#unknown", link + "&extra=private"):
                self.assertEqual(lookup(invalid), invalid)

    def test_store_urls_preserve_the_free_and_paid_ids(self):
        import runpy
        inspection_query = runpy.run_path(str(self.script))["inspection_query"]
        base = "https://www.sandbase.ai/"
        for suffix in ("", "-1214"):
            model = "deepseek/deepseek-v4.1-flash" + suffix
            self.assertEqual(inspection_query(base + "models/" + model + "-free#pricing"), model + ":free")
            self.assertEqual(inspection_query(base + "models/" + model), model)
        self.assertEqual(inspection_query(base + "models/demo/chat-free"), "demo/chat-free")
        for path in ("apis/exa/search", "model/exa/search/"):
            self.assertEqual(inspection_query(base + path), "exa/search")
        for path in ("models/exa/../search", "apis/exa/search?token=private", "models/exa/%20"):
            self.assertEqual(inspection_query(base + path), base + path)

    def test_reject_non_model_links(self):
        base = "https://github.com/sandbaseai/sandbase/blob/main/docs/models/"
        for path in ("catalog/index.json", "catalog/models/exa/search.md", "docs/models/exa/search.json",
                     "catalog/models/exa/%2e%2e/search.json", "catalog/models/exa/search.json?token=private"):
            value = "https://raw.githubusercontent.com/sandbaseai/sandbase/main/" + path
            self.assertEqual(self.invoke("--show", value).returncode, 2)
        for ref in ("feature", "ab12", "a" * 39, "g" * 40, "f" * 41):
            url = base.replace("/main/", f"/{ref}/") + "exa/search.md"
            self.assertEqual(self.invoke("--show", url).returncode, 2)
        for suffix in ("../exa/search.md", "exa/%2e%2e/search.md", "exa/search.md?other=id", "exa/search~20extra.md"):
            for option in ("--show", "--search"):
                self.assertEqual(self.invoke(option, base + suffix).returncode, 2)

    def test_show_single_catalog_link_without_dropping_filters(self):
        (self.script.parents[2] / "missing.json").write_text(json.dumps({"name": "exa/search"}), encoding="utf-8")
        for lang in ("", "zh/"):
            base = "https://sandbaseai.github.io/cli/" + lang + "catalog/?client=cursor&shell=cmd&python=py#filters="
            for query in ("exa%2Fsearch", "sandbase_exa_search"):
                result = self.invoke("--show", base + "q=" + query, "--json")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)["name"], "exa/search")
            for fragment in ("q=secret", "q=exa/search&free=1", "q=exa/search&type=api", "q=exa/search&limit=1",
                             "q=exa/search&q=demo/tool", "q=exa/../search", "q=exa%2Fsearch%FF"):
                result = self.invoke("--show", base + fragment)
                self.assertEqual(result.returncode, 2)
                self.assertIn("--search", result.stderr)
                self.assertNotIn("secret", result.stderr)

    def test_shared_catalog_links_reproduce_local_filters(self):
        for lang in ("", "zh/"):
            base = "https://sandbaseai.github.io/cli/" + lang + "catalog/#filters="
            for fragment, args in [
                ("q=exa+search&type=api", ["--search", "exa search", "--type", "api"]),
                ("q=%E7%BD%91%E9%A1%B5%E6%90%9C%E7%B4%A2", ["--search", "网页搜索"]),
                ("type=api", ["--type", "api"]),
                ("type=api&limit=1", ["--type", "api", "--limit", "1"]),
                ("free=1", ["--free-only"]),
                ("q=demo%2Ftool&free=1&type=api", ["--search", "demo/tool", "--free-only", "--type", "api"]),
            ]:
                actual = self.invoke("--search", base + fragment)
                expected = self.invoke(*args)
                self.assertEqual(actual.returncode, 0, actual.stderr)
                self.assertEqual((actual.stdout, actual.stderr), (expected.stdout, expected.stderr))

    def test_shared_links_match_the_web_first_page_without_changing_plain_search(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"] = [dict(data["models"][0], name=f"demo/{i}") for i in range(24)]
        data["count"] = len(data["models"])
        path.write_text(json.dumps(data), encoding="utf-8")
        plain = self.invoke("--type", "api")
        self.assertEqual(len(plain.stdout.splitlines()[1:]), 20)
        for lang in ("", "zh/"):
            link = f"https://sandbaseai.github.io/cli/{lang}catalog/#filters=type=api"
            for suffix, flags, expected in [("", [], 15), ("&limit=22", [], 22), ("", ["--limit", "21"], 21)]:
                result = self.invoke("--search", link + suffix, *flags)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(len(result.stdout.splitlines()[1:]), expected)
                self.assertEqual(result.stdout, self.invoke("--type", "api", "--limit", str(expected)).stdout)

    def test_explicit_limit_overrides_shared_limit(self):
        link = "https://sandbaseai.github.io/cli/catalog/#filters=type=api&limit=1"
        self.assertEqual(self.invoke("--search", link, "--limit", "2").stdout,
                         self.invoke("--type", "api", "--limit", "2").stdout)

    def test_invalid_shared_links_fail_without_echoing_private_fields(self):
        base = "https://sandbaseai.github.io/cli/catalog/#filters="
        for fragment in ("q=%E7%BD", "q=private%2", "q=private&", "q=%ff", "q=private&type",
                         "q=a&limit=0", "limit=3", "q=a&limit=101", "q=a&limit=1&limit=2",
                         "q=a&limit=1.2", "", "q=", "free=0", "type=unknown", "q=x&q=y", "extra=private", "q=" + "😀" * 129):
            result = self.invoke("--search", base + fragment)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("private", result.stderr)
            self.assertIn("Copy the full", result.stderr)
        self.assertEqual(self.invoke("--search", base + "type=api", "--type", "llm").returncode, 2)
        self.assertEqual(self.invoke("--search", "https://example.org/cli/catalog/#filters=q=x").returncode, 2)

    def test_embedding_input_only(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, kind in zip(data["models"], ("embedding", "llm")):
            row.update(type=kind, price={"usd_per_million_tokens": {"input": 1, "output": 0}})
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("demo/tool", self.invoke("--price-sort", "input").stdout)
        out = self.invoke("--price-sort", "output").stdout
        self.assertIn("exa/search", out)
        self.assertNotIn("demo/tool", out)
        self.assertIn("--price-sort input", self.invoke("--type", "embedding", "--price-sort", "output").stderr)

        for locale in ("", "zh/"):
            link = f"https://sandbaseai.github.io/cli/{locale}catalog/#filters=type=embedding&sort=output"
            for flags in ([], ["--price-sort", "output"]):
                result = self.invoke("--search", link, *flags, "--json")
                hint = json.loads(result.stdout)["hint"]
                self.assertIn("sort=output to sort=input", hint)
                self.assertEqual("--price-sort input" in hint, bool(flags))
                self.assertIn(hint, result.stderr)
                fixed = self.invoke("--search", link.replace("sort=output", "sort=input"),
                                    *(["--price-sort", "input"] if flags else []), "--json")
                self.assertEqual([m["name"] for m in json.loads(fixed.stdout)["models"]], ["demo/tool"])

    def test_price_order_keeps_units_separate_and_preserves_zero_and_ties(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        prices = [
            {"usd_per_call": 2}, {"usd_reference": 0.01}, {"usd_per_call": 0},
            {"usd_per_call": 2}, {"usd_from": 0.001, "usd_to": 1},
            {"usd_per_million_tokens": {"input": 1, "output": 3}},
            {"usd_per_million_tokens": {"input": 2, "output": 0}},
            {"usd_per_call": False}, {"usd_per_call": -1},
            {"usd_per_million_tokens": {"input": 0, "output": 0}, "usd_from": 0.04, "usd_to": 0.04},
        ]
        data["models"] = [dict(data["models"][0], name=f"demo/{i}", price=price)
                          for i, price in enumerate(prices)]
        data["count"] = len(prices)
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("--show demo/1", self.invoke("--limit", "2").stderr)
        self.assertNotIn("usd_reference", self.invoke("--limit", "1").stderr)
        self.assertNotIn("usd_reference", self.invoke("--price-sort", "call").stderr)
        for unit, ids in [("call", [2, 0, 3]), ("input", [5, 6]), ("output", [6, 5])]:
            result = self.invoke("--price-sort", unit)
            self.assertEqual([line.split()[0] for line in result.stdout.splitlines()[1:]],
                             [f"demo/{i}" for i in ids])
            self.assertIn(f"Excluded {len(prices) - len(ids)}", result.stderr)
            link = "https://sandbaseai.github.io/cli/catalog/#filters=sort=" + unit
            self.assertIn("Remove --price-sort", result.stderr)
            shared = self.invoke("--search", link)
            self.assertIn("Remove --search and its sort-only link", shared.stderr)
            filtered = self.invoke("--search", link + "&q=demo")
            self.assertIn(f"Remove sort={unit} and its adjacent &", filtered.stderr)
            self.assertEqual(shared.stdout, result.stdout)
        self.assertEqual(self.invoke("--search", link, "--price-sort", "call").returncode, 2)
        self.assertEqual(self.invoke("--search", link + "&sort=call").returncode, 2)
        self.assertEqual(self.invoke("--price-sort", "input", "--show", "demo/5").returncode, 2)

    def test_exact_title_first(self):
        result = self.invoke("--search", "EXA  Search", "--limit", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("exa/search", result.stdout)
        self.assertNotIn("demo/tool", result.stdout)

    def test_cross_field_search(self):
        result = self.invoke("--search", "web neural Example")
        self.assertIn("1 of 2", result.stdout)
        self.assertIn("exa/search", result.stdout)

    def test_repeated_selectors_do_not_override_or_echo_values(self):
        for option, first, last in [
            ("--show", "private/first", "private/last"),
            ("--search", "private term", "private replacement"),
            ("--type", "api", "video"),
            ("--price-sort", "call", "input"),
            ("--limit", "1", "10"),
        ]:
            result = self.invoke(option, first, f"{option}={last}", "--json")
            self.assertEqual(result.returncode, 2, option)
            self.assertEqual(result.stdout, "")
            self.assertIn(option + " only once", result.stderr)
            self.assertNotIn("private", result.stderr)

    def test_inspection_rejects_listing_options_before_catalog_access(self):
        (self.script.parents[2] / "catalog/index.json").unlink()
        for option, value in [("--search", "secret"), ("--type", "video"),
                              ("--price-sort", "call"), ("--limit", "5")]:
            result = self.invoke(option, value, "--show", "private/id", "--json")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertIn(option, result.stderr)
            self.assertIn("--show", result.stderr)
            self.assertNotIn("private", result.stderr)
            self.assertNotIn("secret", result.stderr)

    def test_recovery(self):
        self.assertIn("exa/search", self.invoke("--show", "exa/serch").stderr)
        self.assertIn("--remote", self.invoke("--show", "exa/search").stderr)
        self.assertIn("Catalog types: api", self.invoke("--type", "apis").stderr)
        self.assertEqual(self.invoke("--limit", "-1").returncode, 2)

    def test_remote_free_only_uses_validated_subset_and_recovers(self):
        import io
        import runpy
        from unittest.mock import Mock, patch

        main = runpy.run_path(str(self.script))["main"]
        row = dict(name="demo/chat:free", type="llm", vendor="Demo", description="chat", tags=["chat"], price={})
        full = dict(models=[row], count=1, generated_at="today")
        small = dict(full, scope="free")
        for first in [small, OSError("offline"), {}, dict(small, count=2),
                      dict(small, models=[dict(row, name="demo/chat:free-preview")])]:
            fetch = Mock(side_effect=[first, full])
            with patch.dict(main.__globals__, load=fetch):
                with patch("sys.argv", ["catalog", "--remote", "--search", "免费聊天"]), \
                        patch("sys.stdout", new_callable=io.StringIO) as out, \
                        patch("sys.stderr", new_callable=io.StringIO):
                    main()
                expected = ["catalog/free.json"]
                if first is not small:
                    expected.append("catalog/index.json")
                self.assertEqual([c.args[0] for c in fetch.call_args_list], expected)
                self.assertIn("demo/chat:free", out.getvalue())
                self.assertNotIn("preview", out.getvalue())

    def test_remote_free_inspection_uses_record_path_and_falls_back_on_misses(self):
        import io
        import runpy
        from unittest.mock import Mock, patch

        main = runpy.run_path(str(self.script))["main"]
        row = dict(name="demo/chat:free", type="llm", vendor="Demo", description="chat",
                   tags=["chat"], price={}, record="catalog/models/demo/chat~3Afree.json")
        full = dict(models=[row], count=1, generated_at="today")
        record = {"name": row["name"], "input_schema": {}}
        link = "https://sandbaseai.github.io/cli/zh/?python=py&model=demo%2Fchat%3Afree&shell=cmd#inspect"
        for item in [row, dict(row, record=""), dict(row, name="demo/other:free")]:
            small = dict(full, scope="free", models=[item])
            fetch = Mock(side_effect=[small, record] if item is row else [small, full, record])
            with patch.dict(main.__globals__, load=fetch), \
                    patch("sys.argv", ["catalog", "--remote", "--show", link, "--json"]), \
                    patch("sys.stdout", new_callable=io.StringIO) as out:
                main()
            expected = ["catalog/free.json"]
            if item is not row:
                expected.append("catalog/index.json")
            self.assertEqual([c.args[0] for c in fetch.call_args_list], expected + [row["record"]])
            self.assertEqual(json.loads(out.getvalue()), record)

    def test_remote_progress_reports_first_chunk_and_rejects_truncation(self):
        import io
        import runpy
        from unittest.mock import patch

        load = runpy.run_path(str(self.script))["load"]
        payload = b'{"x":1234}'
        err = io.StringIO()

        class SlowResponse(io.BytesIO):
            headers = {"Content-Length": str(len(payload))}

            def read1(self, size):
                if self.tell() == 2:
                    self.first_update = err.getvalue()
                return self.read(2)

        response = SlowResponse(payload)
        with patch("urllib.request.urlopen", return_value=response), \
                patch("sys.stderr", err), patch.object(err, "isatty", return_value=True), \
                patch("time.monotonic", return_value=1):
            self.assertEqual(load("catalog/index.json", True), {"x": 1234})
        self.assertIn("Received 2 bytes / 10 bytes", response.first_update)
        self.assertIn("Received 10 bytes / 10 bytes", err.getvalue())
        self.assertEqual(err.getvalue().count("Received"), 2)
        with patch("urllib.request.urlopen", return_value=SlowResponse(b"{}")), \
                patch("sys.stderr", new_callable=io.StringIO) as quiet:
            with self.assertRaisesRegex(ValueError, "Incomplete download"):
                load("catalog/index.json", True)
            self.assertEqual(quiet.getvalue(), "")

    def test_remote_gzip_and_plain_json(self):
        import gzip
        import io
        import runpy
        from unittest.mock import patch

        load = runpy.run_path(str(self.script))["load"]
        payload = json.dumps({"title": "Search" * 12000}).encode()
        for encoding, data in [("gzip", gzip.compress(payload)), ("identity", payload)]:
            with self.subTest(encoding=encoding):
                response = io.BytesIO(data)
                response.headers = {"Content-Encoding": encoding}
                with patch("urllib.request.urlopen", return_value=response) as fetch, \
                        patch("sys.stderr", new_callable=io.StringIO) as err, \
                        patch.object(err, "isatty", return_value=True), \
                        patch("sys.stdout", new_callable=io.StringIO) as out:
                    self.assertEqual(load("catalog/index.json", True), json.loads(payload))
                    self.assertEqual(fetch.call_args.args[0].get_header("Accept-encoding"), "gzip")
                    self.assertIn("Fetching catalog/index.json", err.getvalue())
                    self.assertIn(f"{len(data):,} bytes", err.getvalue())
                    self.assertEqual(out.getvalue(), "")

    def test_task_tags_outrank_description_and_allow_mixed_language(self):
        index_path = self.script.parents[2] / "catalog/index.json"
        index = json.loads(index_path.read_text(encoding="utf-8"))
        index["models"][0].update(description="Convert text-to-image prompts", tags=["image-to-prompt"])
        index["models"][1].update(tags=["text-to-image"], type="image")
        index_path.write_text(json.dumps(index), encoding="utf-8")
        for query in (
            "画图", "绘图", "生图", "AI绘画", "AI画图",
            "AI生图", "AI绘图", "绘画", "作图", "AI 绘画",
            "文生图", "生成图片", "图片生成", "图像生成", "文本生成图片", "text-to-image", "text to image", "文生图 Example"):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout, query)
            self.assertNotIn("demo/tool", result.stdout, query)
        for term in ("图片反推提示词", "image to prompt"):
            self.assertIn("demo/tool", self.invoke("--search", term).stdout)
        self.assertNotIn("exa/search", self.invoke("--type", "api", "--search", "文生图").stdout)

    def test_chinese_data_queries_are_scoped_to_apis(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0]["type"] = "image"
        for row in data["models"]:
            row["description"] = "Air quality, weather forecast, exchange rates, earthquakes and moon phases"
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("空气质量 接口", "天气预报API", "汇率查询", "地震", "月相 API"):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout, query)
            self.assertNotIn("demo/tool", result.stdout, query)
        self.assertNotIn("exa/search", self.invoke("--type", "image", "--search", "天气预报").stdout)

    def test_chinese_travel_queries(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for query, endpoint in (("航班动态 API", "flight-status"), ("机票查询", "google-flights/search"),
                                ("逆地理编码", "reverse-geocode"), ("邮编查询", "lookup-postal-code"),
                                ("谷歌翻译", "google/translate")):
            data["models"][0].update(name="demo/" + endpoint, type="api")
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertIn("demo/" + endpoint, self.invoke("--search", query).stdout)
        data["models"][0].update(name="geocoding-geo-census/geocode")
        data["models"][1].update(name="openstreetmap/geocode")
        path.write_text(json.dumps(data), encoding="utf-8")
        rows = json.loads(self.invoke("--search", "地址转经纬度", "--json").stdout)["models"]
        self.assertEqual([r["name"] for r in rows], ["openstreetmap/geocode", "geocoding-geo-census/geocode"])

    def test_data_search_prioritizes_endpoint_over_incidental_weather_tags(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(name="other/archive", tags=["weather"], description="Weather forecast archive")
        data["models"][1].update(name="demo/forecast", vendor="Demo", display_name="Demo Weather Forecast")
        path.write_text(json.dumps(data), encoding="utf-8")
        for phrase in ("天气预报", "weather forecast"):
            page = json.loads(self.invoke("--search", phrase, "--json").stdout)
            self.assertEqual([row["name"] for row in page["models"]], ["demo/forecast", "other/archive"])

    def test_web_search_phrases_respect_type_filter(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][1]["tags"] = ["web-search"]
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("Web search", "Web search API", "搜网页", "搜索网页", "联网搜索", "搜网页 Example", "网页搜索接口",
                      "网络搜索 API", "联网搜索API", "Exa 搜索", "Exa Search API", "Exa联网搜索接口"):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout, query)
            self.assertNotIn("demo/tool", result.stdout, query)
        self.assertNotIn("exa/search", self.invoke("--search", "搜网页", "--type", "image").stdout)

    def test_search_distinguishes_examples_from_estimates_and_preserves_json(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        row = data["models"][0]
        row.update(type="video", name="demo/clip", required_inputs=["image", "audio"])
        for price, expected in [
            ({"usd_from": 0.1, "usd_to": 0.8}, "Examples $0.1–$0.8 (not a cap)"),
            ({"usd_from": 0, "usd_to": 0}, "Example $0"),
            ({"usd_reference": 0.2}, "Estimate $0.2"),
        ]:
            row["price"] = {"model": "formula", **price}
            path.write_text(json.dumps(data), encoding="utf-8")
            result = self.invoke("--search", "demo/clip")
            self.assertIn(expected + " | Required: image, audio", result.stdout)
            record = json.loads(self.invoke("--search", "demo/clip", "--json").stdout)["models"][0]
            self.assertEqual(record["price"], row["price"])
            self.assertNotIn("required_inputs", record)

    def test_terminal_pricing_preserves_billing_rules_and_json(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        row = data["models"][0]
        rates = {"model": "per_token", "usd_per_million_tokens": {"input": 1, "output": 3}}
        for price, expected in [
            ({"model": "formula", "usd_reference": 0.01}, "Formula | Estimate $0.01"),
            ({"model": "usage_based", "usd_reference": 0.1}, "Usage-based | Estimate $0.1"),
            ({"model": "per_call", "usd_per_call": 0.02, "free_quota": True}, "$0.02 per call | Shared free quota"),
            ({"model": "per_call", "usd_per_call": 0}, "$0 per call"),
            ({"model": "per_call", "usd_per_call": False}, '"usd_per_call": false'),
            ({"model": "per_call", "usd_per_call": 1, "extra": 3}, '"extra": 3'),
            (dict(rates, text_tiers=[[0, 1, 3], [32000, 2, 5]]), "From 32,000 input tokens: $2 input / $5 output per 1M tokens"),
            (dict(rates, text_tiers=[[0, 1, 3], [0, 2, 5]]), '"text_tiers":'),
            (dict(rates, usd_per_million_tokens={"input": 0.2}), "$0.2 per 1M input tokens"),
        ]:
            row.update(price=price, required_inputs=["query"])
            path.write_text(json.dumps(data), encoding="utf-8")
            result = self.invoke("--search", "demo/tool")
            self.assertIn(expected, result.stdout)
            self.assertIn("Required: query", result.stdout)
            self.assertNotIn(" " * 50, result.stdout)
            page = json.loads(self.invoke("--search", "demo/tool", "--json").stdout)
            self.assertEqual(page["models"][0]["price"], price)

    def test_chinese_family_tasks_without_spaces(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(name="alibaba/wan/demo", type="video", tags=["image-to-video"])
        data["models"][1].update(name="alibaba/happywan/demo", type="video", tags=["image-to-video"],
                                 description="Compatible with alibaba/wan/demo")
        path.write_text(json.dumps(data), encoding="utf-8")
        for term in ("通义万相图生视频", "通义万相 图生视频", "万相视频"):
            result = self.invoke("--search", term)
            self.assertIn("alibaba/wan/demo", result.stdout)
            self.assertNotIn("happywan", result.stdout)

    def test_chinese_media_categories_match_type_without_text(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for term, kind in [("视频", "video"), ("图片模型", "image"), ("音频", "audio")]:
            data["models"][0].update(name="demo/neutral", type=kind, tags=[])
            data["models"][1].update(name="demo/other", type="api", description=term)
            path.write_text(json.dumps(data), encoding="utf-8")
            result = self.invoke("--search", term)
            self.assertIn("demo/neutral", result.stdout)
            self.assertNotIn("demo/other", result.stdout)

    def test_image_tasks_exclude_incidental_mentions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for term, tag in [("图像分割", "segmentation"), ("虚拟试衣", "virtual-try-on"),
                          ("视角调整", "viewpoint-change"), ("扩图", "outpaint")]:
            data["models"][0].update(name="demo/outpaint", type="image", tags=[tag])
            data["models"][1].update(name="demo/other", type="image", tags=[], description=tag)
            path.write_text(json.dumps(data), encoding="utf-8")
            result = self.invoke("--search", term)
            self.assertIn("demo/outpaint", result.stdout)
            self.assertNotIn("demo/other", result.stdout)

    def test_audio_tasks_exclude_incidental_mentions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for term, tag in [("录音降噪", "audio-denoising"), ("声音克隆", "voice-cloning"),
                          ("人声分离", "stem-separation"), ("视频配音", "dubbing")]:
            data["models"][0].update(name="demo/match", type="audio", tags=[tag])
            data["models"][1].update(name="demo/other", type="audio", tags=[], description=tag)
            path.write_text(json.dumps(data), encoding="utf-8")
            result = self.invoke("--search", term)
            self.assertIn("demo/match", result.stdout)
            self.assertNotIn("demo/other", result.stdout)

    def test_spoken_audio_and_transcription_have_opposite_directions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, task in zip(data["models"], ("speech-to-text", "text-to-speech")):
            row.update(name="demo/" + task, type="audio", tags=[task])
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("录音转文字", "录音转文本", "录音转写", "recording transcription", "transcribe recording"):
            self.assertEqual(self.invoke("--search", query).stdout, self.invoke("--search", "speech-to-text").stdout)
        for query in ("speech to text", "audio transcription", "语音 转文本", "speech to text Example",
                      "audio to text", "audio-to-text", "speech recognition", "speech recognition Example",
                      "语音转写", "语音转录", "音频转文本"):
            result = self.invoke("--search", query)
            self.assertIn("demo/speech-to-text", result.stdout)
            self.assertNotIn("demo/text-to-speech", result.stdout)
        result = self.invoke("--search", "text to speech")
        self.assertIn("demo/text-to-speech", result.stdout)
        self.assertNotIn("demo/speech-to-text", result.stdout)

    def test_reverse_search_requires_an_image_input(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, name in zip(data["models"], ("google/lens", "douyin/search/image-search")):
            row.update(name=name, type="api", tags=[], description="visual search")
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("以图搜图", "反向搜图", "reverse image search", "visual search", "Search by image"):
            result = self.invoke("--search", query)
            self.assertIn("google/lens", result.stdout)
            self.assertNotIn("douyin/search/image-search", result.stdout)

    def test_image_sources_and_products_are_distinct(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, name in zip(data["models"], ("bing/reverse-image", "1688/search/by-image")):
            row.update(name=name, type="api", tags=[], description="image-source-search product-image-search")
        path.write_text(json.dumps(data), encoding="utf-8")
        for term in ("图片溯源", "find image source", "Bing 识图", "以图找同款", "search products by image"):
            expected = "1688/search/by-image" if term in ("以图找同款", "search products by image") else "bing/reverse-image"
            result = json.loads(self.invoke("--search", term, "--json").stdout)
            self.assertEqual([row["name"] for row in result["models"]], [expected], term)

    def test_3d_modeling_distinguishes_animation_and_generation(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        mesh, motion = data["models"]
        mesh.update(type="image", name="tencent/hunyuan-3d/demo", tags=["multiview-to-3d"])
        motion.update(type="image", name="demo/motion", description="multiview-to-3d", tags=["text-to-3d", "character-animation"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for term in ("混元 3D", "3D建模", "3D modeling", "多图转3D", "Hunyuan3D 3D建模", "混元3D建模", "腾讯混元 3D 建模", "Hunyuan 3D modeling"):
            page = json.loads(self.invoke("--search", term, "--json").stdout)
            self.assertEqual([row["name"] for row in page["models"]], [mesh["name"]], term)

    def test_cutout_ignores_background_mentions_in_upscaler_copy(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        cutout, upscale = data["models"]
        cutout.update(type="image", name="demo/remove-bg", tags=["image-to-image"])
        upscale.update(type="image", name="demo/upscale", description="remove backgrounds", tags=["upscaling"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for term in ("一键抠图", "去背景", "照片去背景", "background remover", "remove bg", "remove background"):
            page = json.loads(self.invoke("--search", term, "--json").stdout)
            self.assertEqual([row["name"] for row in page["models"]], [cutout["name"]], term)

    def test_upscaling_does_not_mix_media(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for row, kind in zip(data["models"], ("image", "video")):
            row.update(name="demo/" + kind, type=kind, tags=["upscaling"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for query, kind, other in (
                ("图片放大", "image", "video"), ("视频放大", "video", "image"),
                ("图片变清晰", "image", "video"), ("照片 画质增强", "image", "video"),
                ("视频画质修复", "video", "image"), ("photo upscaler", "image", "video"),
                ("video enhancer", "video", "image"),
                ("图片 放大", "image", "video"), ("upscale video", "video", "image")):
            result = self.invoke("--search", query)
            self.assertIn("demo/" + kind, result.stdout)
            self.assertNotIn("demo/" + other, result.stdout)
            conflict = self.invoke("--search", query, "--type", other, "--price-sort", "input")
            self.assertIn("0 of 2", conflict.stdout)
            self.assertIn("requires --type " + kind, conflict.stderr)
        self.assertIn("one task at a time", self.invoke("--search", "图片放大 视频放大").stderr)
        self.assertIn("Remove --price-sort", self.invoke("--search", "图片放大", "--price-sort", "input").stderr)

    def test_input_limits_keep_zero_exact_lengths_and_enum_types(self):
        import runpy
        limits = runpy.run_path(str(self.script))["input_limits"]
        self.assertEqual(list(limits({"minimum": 0, "maximum": 10})), ["Value 0–10"])
        self.assertEqual(list(limits({"minLength": 2, "maxLength": 2})), ["Characters = 2"])
        self.assertEqual(list(limits({"minItems": 1})), ["Items ≥ 1"])
        self.assertEqual(list(limits({"enum": [0, "0", False]})), ['Allowed values 0, "0", false'])
        self.assertEqual(list(limits({"type": "array", "items": {"minimum": -1, "exclusiveMinimum": 0}})),
                         ["Each item: Value > 0"])
        self.assertEqual(list(limits({"exclusiveMaximum": 2, "multipleOf": 0.5})),
                         ["Value < 2", "Multiple of 0.5"])
        self.assertIn("99 total", next(limits({"enum": list(range(99))})))

    def test_input_types_preserve_object_constraints_and_union_types(self):
        import runpy
        describe = runpy.run_path(str(self.script))["input_type"]
        self.assertEqual(describe({"type": "array", "items": {"type": "object"}}), "array<object>")
        self.assertEqual(describe({"anyOf": [{"type": "integer"}, {"type": "null"}]}), "integer | null")
        self.assertEqual(describe({"type": "object", "anyOf": [{"required": ["url"]}]}), "object")
        self.assertEqual(describe({"type": ["number", "string"]}), "number | string")

    def test_field_filter(self):
        props = {"min_price": {"type": "integer"}, "max_price": {"type": "integer"}, "query": {}}
        rec = {"name": "exa/search", "input_schema": {"required": ["query"], "properties": props}}
        (self.script.parents[2] / "missing.json").write_text(json.dumps(rec), encoding="utf-8")
        self.assertIn("Add --field NAME", self.invoke("--show", "exa/search").stdout)
        for term in ("MIN price", "min-price", "min_price"):
            result = json.loads(self.invoke("--show", "exa/search", "--field", term, "--json").stdout)
            self.assertEqual(result["fields"], {"min_price": props["min_price"]})
            self.assertEqual(result["required"], ["query"])
        matches = json.loads(self.invoke("--show", "exa/search", "--field", "price").stdout)
        self.assertEqual(set(matches["fields"]), {"min_price", "max_price"})
        for launcher in ("python3", "py -3"):
            command = launcher + " examples/python/import_catalog.py --show exa/search --field price --json"
            self.assertEqual(json.loads(self.invoke("--show", command).stdout), matches)
            self.assertIn("exa/search", self.invoke("--search", command).stdout)
            self.assertEqual(self.invoke("--show", command, "--field", "query").returncode, 2)
            self.assertEqual(self.invoke("--show", command + " --remote").returncode, 2)

        for typo in ("maxprcie", "MAX-prce", "maxx_price", "max_prize"):
            failure = self.invoke("--show", "exa/search", "--field", typo, "--json")
            self.assertEqual(failure.returncode, 2)
            self.assertEqual(failure.stdout, "")
            self.assertIn("Did you mean --field max_price?", failure.stderr)
            self.assertNotIn(typo, failure.stderr)
        props.update({"start_date": {}, "start_rate": {}})
        (self.script.parents[2] / "missing.json").write_text(json.dumps(rec), encoding="utf-8")
        for term in ("quryxyz", "start_late"):
            failure = self.invoke("--show", "exa/search", "--field", term)
            self.assertIn("Remove --field", failure.stderr)
            self.assertNotIn("Did you mean", failure.stderr)

        for args in (["--field", "price"], ["--show", "exa/search", "--field", "missing-secret"],
                     ["--show", "exa/search", "--field", "price", "--tool-name"],
                     ["--show", "exa/search", "--field", " -_ "]):
            failure = self.invoke(*args)
            self.assertEqual(failure.returncode, 2)
            self.assertNotIn("missing-secret", failure.stderr)

    def test_trip_input_guidance(self):
        root = self.script.parents[2]
        path = root / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for name, example, round_trip in (("google-flights/search", "CDG", True), ("naver/flights", "ICN", True),
                                          ("skyscanner/flights", "95673577", False), ("omio/search", "376217", False)):
            data["models"][1]["name"] = name
            path.write_text(json.dumps(data), encoding="utf-8")
            fields = ["departure_id", "arrival_id", "outbound_date", "return_date"]
            if round_trip:
                fields.append("type")
            record = {"name": name, "input_schema": {"properties": dict.fromkeys(fields, {})}}
            (root / "missing.json").write_text(json.dumps(record), encoding="utf-8")
            output = self.invoke("--show", name).stdout
            self.assertIn(example, output)
            self.assertIn("YYYY-MM-DD", output)
            self.assertEqual('set type to "2"' in output, round_trip)
            self.assertEqual(json.loads(self.invoke("--show", name, "--json").stdout), record)

    def test_media_source_hints_are_scoped(self):
        import runpy
        hint = runpy.run_path(str(self.script))["media_hint"]
        for key, label in (("model_url", "3D model"), ("imgUrl", "Image"), ("base64_image", "Image"),
                           ("mask", "Mask"), ("upload_audio_id", "Audio")):
            self.assertEqual(hint(key, {"description": "File rules."}), label + " input: File rules.")
        field = {"description": "Direct link."}
        for name, key in (("youtube/video-transcript", "id"), ("youtube/video-captions", "videoId"),
                          ("bilibili/transcript", "url"), ("bilibili/transcript", "cid"),
                          ("tiktok/video-transcript-full", "url"), ("douyin/transcript", "url")):
            self.assertEqual(hint(key, field, name), "Video input: Direct link.")
            self.assertEqual(hint(key, field, "demo/search"), "")
        self.assertEqual(hint("url", field, "google/lens"), "Image input: Direct link.")
        self.assertEqual(hint("url", field, "alibaba-com/image-search"), "")
        self.assertEqual(hint("input_url", field, "sandbase/audio-to-midi"), "Audio input: Direct link.")
        self.assertEqual(hint("input_url", field, "example/search"), "")

    def test_snapshot_price_changes(self):
        import runpy
        check = runpy.run_path(str(self.script))["check_record"]
        model = {"name": "demo/api", "type": "api", "price": {"model": "per_call", "usd_per_call": 0}}
        record = {"name": "demo/api", "pricing": {"currency": "USD", "model": "per_call", "per_call": 0}}
        check({"catalog_version": "1"}, model, record)
        for change in ({"per_call": 1}, {"free_quota": {"daily_calls_per_org": 100}}, {"currency": "EUR"}):
            with self.assertRaises(ValueError):
                check({"catalog_version": "1"}, model, dict(record, pricing=dict(record["pricing"], **change)))

    def test_mixed_snapshot_fails_before_printing_details(self):
        root = self.script.parents[2]
        path = root / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["catalog_version"] = "1"
        path.write_text(json.dumps(data), encoding="utf-8")
        for record in ({"name": "exa/search:free"}, {"name": "exa/search", "type": "video"},
                       {"name": "exa/search", "input_schema": {"required": ["query"]}},
                       {"name": "exa/search", "input_schema": ["invalid"]}):
            (root / "missing.json").write_text(json.dumps(record), encoding="utf-8")
            for flags in ([], ["--json"], ["--field", "query"]):
                result = self.invoke("--show", "exa/search", *flags)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("same snapshot", result.stderr)

    def test_required_inputs_and_missing_schema(self):
        record = self.script.parents[2] / "missing.json"
        record.write_text(json.dumps({"name": "exa/search", "input_schema": {
            "properties": {"query": {}, "limit": {}}, "required": ["query"], "anyOf": [{}]}}), encoding="utf-8")
        output = self.invoke("--show", "exa/search").stdout
        self.assertIn("Required inputs: query", output)
        self.assertIn("query*, limit", output)
        self.assertIn("Additional rules", output)
        record.write_text(json.dumps({"name": "exa/search", "input_schema": {
            "properties": {"audio": {"type": "string", "description": "MP3 up to 250 MB."}},
            "required": ["audio"]}}), encoding="utf-8")
        self.assertIn("Audio input: MP3 up to 250 MB.", self.invoke("--show", "exa/search").stdout)
        keys = ["reference_image_urls", "video", "video_id"]
        record.write_text(json.dumps({"name": "exa/search", "input_schema": {
            "properties": {k: {"description": k + " hint"} for k in keys}, "required": keys}}), encoding="utf-8")
        output = self.invoke("--show", "exa/search").stdout
        self.assertIn("Image input: reference_image_urls hint", output)
        self.assertIn("Video input: video hint", output)
        self.assertNotIn("video_id hint", output)
        record.write_text(json.dumps({"name": "exa/search", "input_schema": {"properties": {
            "garment_image_url": {"type": "string", "description": "Garment photo."},
            "duration": {"description": "Seconds.", "default": 5, "enum": list(range(3, 11))},
            "resolution": {"type": "string", "default": "720p", "enum": ["720p", "1080p"]},
            "generate_audio": {"type": "boolean", "default": False, "description": "Toggle audio."}}}}), encoding="utf-8")
        output = self.invoke("--show", "exa/search").stdout
        self.assertIn("Additional garment_image_url", output)
        self.assertIn("Image input: Garment photo.", output)
        self.assertIn("duration · enum · Allowed values 3, 4, 5, 6, 7, 8, 9, 10", output)
        self.assertIn("Default 5 · Seconds.", output)
        self.assertIn('Default "720p"', output)
        self.assertIn("Default false · Toggle audio.", output)
        self.assertNotIn("Audio input: Toggle audio.", output)
        record.write_text(json.dumps({"name": "exa/search"}), encoding="utf-8")
        output = self.invoke("--show", "exa/search").stdout
        self.assertIn("No parameter list", output)
        self.assertNotIn("Add --field", output)
        missing = self.invoke("--show", "exa/search", "--field", "private-value", "--json")
        self.assertEqual(missing.returncode, 2)
        self.assertEqual(missing.stdout, "")
        self.assertIn("No parameter list", missing.stderr)
        self.assertIn("Remove --field", missing.stderr)
        self.assertNotIn("private-value", missing.stderr)
        self.assertNotIn("parameters: \n", output)

    def test_suggestions_restore_published_case_without_selecting_a_model(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0]["name"] = "Exa/Search:free"
        data["models"][1]["name"] = "Exa/Search"
        path.write_text(json.dumps(data), encoding="utf-8")
        for mode, query in [("--show", "EXA/SEARCH"), ("--show", "EXA/SERACH"),
                            ("--search", "EXA/SERACH")]:
            result = self.invoke(mode, query)
            self.assertIn("Did you mean Exa/Search", result.stderr)
            self.assertNotIn("Exa/Search", result.stdout)
        result = self.invoke("--show", "EXA/SEARCH:FREE", "--free-only", "--json")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("Did you mean Exa/Search:free?", result.stderr)

    def test_show_excludes_weak_and_unrelated_suggestions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for name, typo in (("exa/answer", "exa/serch"), ("v2ex/search", "exaa/search")):
            data["models"][0]["name"] = name
            path.write_text(json.dumps(data), encoding="utf-8")
            result = self.invoke("--show", typo, "--json")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertIn("Did you mean exa/search?", result.stderr)
            self.assertNotIn(name, result.stderr)

    def test_vendor_corrections_only_for_unique_unknown_vendors(self):
        for typo in ("eax", "exxa", "ea", "exb"):
            for mode in ("--show", "--search"):
                result = self.invoke(mode, typo + "/search")
                self.assertIn("Did you mean exa/search?", result.stderr)
                self.assertNotIn("exa/search", result.stdout)
        self.assertNotIn("Did you mean", self.invoke("--search", "eax/search", "--type", "llm").stderr)
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for name in ("eax/other", "eaz/search"):
            data["models"][0]["name"] = name
            path.write_text(json.dumps(data), encoding="utf-8")
            for mode in ("--show", "--search"):
                self.assertNotIn("Did you mean", self.invoke(mode, "eax/search").stderr)

    def test_json_corrections_are_separate_from_matches_and_respect_filters(self):
        for term in ("exa/serch", "eax/search"):
            result = self.invoke("--search", term, "--json")
            self.assertEqual(result.returncode, 0)
            page = json.loads(result.stdout)
            self.assertEqual((page["matched"], page["count"], page["models"]), (0, 0, []))
            self.assertEqual(page["suggested_ids"], ["exa/search"])
            self.assertIn(page["hint"], result.stderr)
            self.assertNotIn(term, result.stdout)
            for filters in (["--type", "llm"], ["--free-only"]):
                filtered = self.invoke("--search", term, "--json", *filters)
                self.assertEqual(json.loads(filtered.stdout)["suggested_ids"], [])
        conflict = self.invoke("--search", "图片放大", "--type", "video", "--json")
        self.assertIn("--type image", json.loads(conflict.stdout)["hint"])
        invalid = self.invoke("--search", "exa/serch", "--type", "invalid", "--json")
        self.assertEqual(invalid.returncode, 2)
        self.assertEqual(invalid.stdout, "")
        self.assertIn("Choose --type", invalid.stderr)
        self.assertNotIn("invalid", invalid.stderr)

    def test_typo_suggestions_respect_price_units_and_zero_rates(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][1]["price"] = {"usd_per_call": 0}
        path.write_text(json.dumps(data), encoding="utf-8")
        for unit in ("input", "call"):
            result = self.invoke("--search", "exa/serch", "--price-sort", unit, "--json")
            self.assertIn("Did you mean exa/search?", result.stderr)
            self.assertEqual("Remove --price-sort" in result.stderr, unit == "input")
            self.assertEqual(json.loads(result.stdout)["models"], [])

        link = "https://sandbaseai.github.io/cli/catalog/#filters=q=exa%2Fserch&sort=input"
        hint = json.loads(self.invoke("--search", link, "--json").stdout)["hint"]
        self.assertIn("Remove sort=input and its adjacent &", hint)
        self.assertNotIn("--price-sort", hint)

        data["models"][0].update(name="exa/serrch", price={"usd_per_million_tokens": {"input": 1}})
        path.write_text(json.dumps(data), encoding="utf-8")
        result = self.invoke("--search", "exa/serch", "--price-sort", "call")
        self.assertIn("Did you mean exa/search?", result.stderr)
        self.assertNotIn("exa/serrch", result.stderr)

    def test_spoken_id_precedes_incidental_matches(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(name="wechat-mp/account-basic-info", tags=["article", "search"])
        data["models"][1].update(name="wechat-mp/article-search")
        path.write_text(json.dumps(data), encoding="utf-8")
        page = json.loads(self.invoke("--search", "WeChat MP article search", "--json").stdout)
        self.assertEqual([row["name"] for row in page["models"]],
                         ["wechat-mp/article-search", "wechat-mp/account-basic-info"])

    def test_tool_typos_suggest_ids_without_selecting_a_model(self):
        typo = "sandbase_exa_seach"
        show = self.invoke("--show", typo, "--json")
        self.assertEqual(show.returncode, 2)
        self.assertEqual(show.stdout, "")
        self.assertIn("Did you mean exa/search?", show.stderr)
        search = json.loads(self.invoke("--search", typo, "--json").stdout)
        self.assertEqual(search["models"], [])
        self.assertEqual(search["suggested_ids"], ["exa/search"])
        for option in (["--type", "video"], ["--free-only"]):
            filtered = self.invoke("--search", typo, *option, "--json")
            self.assertEqual(json.loads(filtered.stdout)["suggested_ids"], [])
        for value in ("sandbase_other_seach", "sandbase_exa_seach_free", "sandbase_exa_unrelated"):
            self.assertNotIn("Did you mean", self.invoke("--show", value).stderr)
        self.assertNotIn("Did you mean", self.invoke("--show", typo, "--free-only").stderr)

    def test_typo_suggestions_keep_free_and_type_filters(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(name="demo/chat:free", type="llm")
        data["models"][1].update(name="demo/chat:free-preview", type="llm")
        path.write_text(json.dumps(data), encoding="utf-8")
        for mode in ("--show", "--search"):
            result = self.invoke(mode, "demo/cht:free")
            self.assertIn("Did you mean demo/chat:free?", result.stderr)
            self.assertNotIn("preview", result.stderr)
            self.assertNotIn("demo/chat:free", result.stdout)
        wrong_type = self.invoke("--search", "demo/cht:free", "--type", "video")
        self.assertNotIn("Did you mean", wrong_type.stderr)

    def test_markdown_catalog_links(self):
        import runpy
        parse = runpy.run_path(str(self.script))["inspection_query"]
        self.assertEqual(parse("[`exa/search`](../models/exa/search.md)"), "exa/search")
        self.assertEqual(parse("[demo/chat:free](docs/models/demo/chat~3Afree.md)"), "demo/chat:free")
        for text in ("[demo/chat:free](models/demo/chat.md)", "[exa/search](https://example.org/models/exa/search.md)"):
            self.assertEqual(parse(text), text)

    def test_pasted_search_ids(self):
        expected = self.invoke("--search", "exa/search", "--json")
        self.assertIn("exa/search", expected.stdout)
        for term in ("模型 ID：**`exa/search`**。", "「ｅｘａ／ｓｅａｒｃｈ」", "“exa/\u200bsearch”",
                     "API ID: exa/search,", "**exa/search**", "exa/search。"):
            self.assertEqual(self.invoke("--search", term, "--json").stdout, expected.stdout, term)
        import runpy
        normalize = runpy.run_path(str(self.script))["search_text"]
        self.assertEqual(normalize("**demo/chat:free**。"), "demo/chat:free")
        for term in ("**exa/search", "“exa/search’", "exa/search。其他内容", "exa/search.", "search words!"):
            self.assertEqual(normalize(term), term)

    def test_search_keyboard_variants(self):
        for term, canonical in [("提取 B 站字幕", "提取b站字幕"), ("Ｂ站字幕", "b站字幕"),
                                ("免费ＡＰＩ", "免费API"), ("ｅｘａ／ｓｅａｒｃｈ", "exa/search"),
                                ("exa/\u200bsearch", "exa/search")]:
            self.assertEqual(self.invoke("--search", term, "--json").stdout,
                             self.invoke("--search", canonical, "--json").stdout, term)
        self.assertNotEqual(self.invoke("--show", "ｅｘａ／ｓｅａｒｃｈ").returncode, 0)

    def test_video_transcripts(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = [dict(data["models"][0], name=name, vendor=vendor, display_name=title, description="Video transcript")
                for name, vendor, title in [("douyin/transcript", "Douyin", "Douyin Video Transcripts"),
                                            ("youtube/video-captions", "YouTube", "Video Captions"),
                                            ("youtube/video-captions-result", "YouTube", "Video Captions Job Result"),
                                            ("other/events-transcript", "Other", "Earnings call"),
                                            ("xiaohongshu/note-comment", "Xiaohongshu", "Note Comments"),
                                            ("xiaohongshu/search-note", "Xiaohongshu", "Note Search"),
                                            ("xiaohongshu/note-detail", "Xiaohongshu", "Note Details"),
                                            ("bilibili/video-caption", "Bilibili", "Video Captions")]]
        data.update(models=rows, count=len(rows))
        path.write_text(json.dumps(data), encoding="utf-8")
        for term, expected in [("抖音视频转文字", [0]), ("YouTube字幕", [1]), ("视频提取字幕", [0, 1, 7]),
                               ("ＹｏｕＴｕｂｅ 字幕", [1]), ("提取抖音视频字幕", [0]), ("extract YouTube subtitles", [1]),
                               ("小红书笔记评论", [4]), ("小红书搜索笔记", [5]), ("小红书 笔记详情", [6]),
                               ("抖音提取文案", [0]), ("提取抖音视频文案", [0]),
                               ("YouTube 视频转录", [1]), ("transcribe YouTube video", [1]),
                               ("transcribe a Bilibili video", [7]), ("transcribe videos", [0, 1, 7]),
                               ("提取 B 站字幕", [7]), ("video to text", [0, 1, 7]), ('platform:"YouTube" 字幕', [1])]:
            result = self.invoke("--search", term, "--json")
            self.assertEqual([r["name"] for r in json.loads(result.stdout)["models"]],
                             [rows[i]["name"] for i in expected], term)

    def test_quota_tasks_keep_platform_and_ignore_metrics_in_descriptions(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data["models"]
        rows[0].update(name="douyin/video-comments", vendor="Douyin", price={"free_quota": True})
        rows[1].update(name="douyin/video-metrics", vendor="Douyin", price={"free_quota": True},
                       description="Count video comments")
        rows.extend([dict(rows[0], vendor="Other", name="other/video-comments", description="Douyin"),
                     dict(rows[0], name="douyin/paid-comments", price={})])
        data["count"] = len(rows)
        path.write_text(json.dumps(data), encoding="utf-8")
        for q in ("抖音免费接口评论", "Douyin free API 视频评论", "抖音 免费 API 评论", "Douyin free API comments", "Douyin free API comment"):
            result = self.invoke("--search", q)
            self.assertIn("douyin/video-comments", result.stdout)
            self.assertIn("1 of 4", result.stdout)

        for term in ('platform:"Douyin" 评论', "抖音评论", "Douyin 评论", "评论 vendor:douyin", 'platform:"Douyin" comments'):
            page = json.loads(self.invoke("--search", term, "--json").stdout)
            self.assertEqual([row["name"] for row in page["models"]],
                             ["douyin/video-comments", "douyin/paid-comments"], term)

        rows.extend(dict(rows[0], name="douyin/" + name) for name in
                    ("hot-comment-tokens", "check-allow-comment-with-pic", "video-sub-comment", "item-report-comments"))
        data["count"] = len(rows)
        path.write_text(json.dumps(data), encoding="utf-8")
        for term, names in [("抖音评论", ["video-comments", "paid-comments", "video-sub-comment", "item-report-comments"]),
                            ("抖音评论回复", ["video-sub-comment"]), ("抖音评论热词", ["hot-comment-tokens"])]:
            page = json.loads(self.invoke("--search", term, "--json").stdout)
            self.assertEqual([row["name"] for row in page["models"]], ["douyin/" + name for name in names], term)

    def test_shared_api_quota_is_separate_from_free_models(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][1]["vendor"] = "Douyin"
        data["models"][1]["price"]["free_quota"] = True
        data["models"][0]["price"]["free_quota"] = "false"
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("exa free APIs", "抖音 免费 API", "免费API抖音", "抖音免费API", "抖音免费接口", "免费额度抖音",
                      "Free quota APIs", "free API quota", "free quota", "Douyin free API allowance", "免费额度API", "免费配额", "免费 API 额度", "抖音免费配额API",
                      "free APIs", "free data APIs", "free search API", "免费搜索接口", "免费 搜索 API", "免费数据接口", "免费 API", "免费接口", "free api exa", "免费API exa/search",
                      "https://sandbaseai.github.io/cli/catalog/#filters=q=free+API"):
            result = self.invoke("--search", query)
            self.assertIn("exa/search", result.stdout, query)
            self.assertNotIn("demo/tool", result.stdout)
            self.assertIn("sandbase balance", result.stderr)
        for vendor, term in (("Bing Maps", "必应地图免费接口"), ("App Store", "免费额度苹果商店"),
                             ("Toutiao", "今日头条免费API")):
            data["models"][1]["vendor"] = vendor
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertIn("exa/search", self.invoke("--search", term).stdout, term)
        data["models"][1]["vendor"] = "Douyin"
        data["models"][0].update(price={"free_quota": True}, description="mentions Douyin")
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertNotIn("demo/tool", self.invoke("--search", "Douyin free API").stdout)
        self.assertIn("separate limits", self.invoke("--search", "free api", "--free-only").stderr)
        self.assertIn("0 of 2", self.invoke("--search", "free api", "--type", "llm").stdout)

    def test_capabilities_require_all_tags(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(type="llm", tags=["vision"], description="reasoning function_calling")
        data["models"][1].update(name="demo/chat:free", type="llm", tags=["vision", "reasoning", "function_calling"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("推理 视觉", "免费推理", "工具调用", "视觉模型 函数调用",
                      "tool calling", "function calling", "free reasoning models", "free vision models", "vision models tool calling"):
            result = self.invoke("--search", query)
            self.assertIn("demo/chat:free", result.stdout, query)
            self.assertNotIn("demo/tool", result.stdout)
        self.assertIn("0 of 2", self.invoke("--search", "推理", "--type", "api").stdout)

    def test_planned_models_are_discoverable_but_not_capability_matches(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(type="llm", tags=["vision"], status="coming_soon")
        data["models"][1].update(type="llm", tags=["vision", "coming-soon"])
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("视觉", "vision models"):
            self.assertIn("0 of 2", self.invoke("--search", query).stdout)
        for name in ("demo/tool", "exa/search"):
            self.assertIn("Coming soon", self.invoke("--search", name).stdout)
            upcoming = self.invoke("--show", name, "--tool-name")
            self.assertIn("Coming soon", upcoming.stderr)
            self.assertEqual(upcoming.stdout, "")

    def test_free_suffix_excludes_paid_lookalikes(self):
        path = self.script.parents[2] / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["models"][0].update(name="demo/chat:free-preview", description="Free models :free 免费模型")
        data["models"][1].update(name="demo/chat:free", type="llm")
        path.write_text(json.dumps(data), encoding="utf-8")
        for query in ("免费模型", "免费", "免费模型 demo", "free models", ":free",
                      "demo/chat:free", "免费聊天", "免费对话模型", "免费 聊天", "free chat", "demo free models",
                      "free llm", "Free LLMs", "免费大模型", "免费 大模型", "免费语言模型", "免费LLM", "demo free LLMs", "free chat models", "free language model"):
            result = self.invoke("--search", query)
            self.assertEqual(result.returncode, 0)
            self.assertIn("demo/chat:free ", result.stdout)
            self.assertNotIn("preview", result.stdout)
            self.assertIn("eligibility", result.stderr)
        for query in ("免费文生图", "免费画图", "免费AI绘画"):
            self.assertIn("--free-only", self.invoke("--search", query).stderr)
        literal = self.invoke("--search", "free")
        self.assertIn("preview", literal.stdout)
        self.assertIn("may be paid", literal.stderr)
        self.assertIn("0 of 2", self.invoke("--search", "free llm", "--type", "api").stdout)
        api = self.invoke("--free-only", "--type", "api")
        self.assertIn("0 of 2", api.stdout)
        self.assertIn("free_api_quota.remaining", api.stderr)
        self.assertIn("sandbase balance --json", api.stderr)
        self.assertNotIn("free_api_quota", self.invoke("--free-only", "--type", "video").stderr)
        self.assertIn("0 of 2", self.invoke("--free-only", "--search", "other").stdout)
        self.assertEqual(self.invoke("--free-only", "--show", "demo/chat").returncode, 2)

    def test_pricing_link_validation_before_reading_catalog(self):
        for link in (" ", "https://other.example/cli/?model=exa/search",
                     "https://sandbaseai.github.io/cli/?model=exa/search&model=",
                     "https://sandbaseai.github.io/cli/?model=other/id#preview",
                     "https://sandbaseai.github.io/cli/?model=exa/search&model=exa/search#preview",
                     "https://sandbaseai.github.io/cli/?model=exa/search&token=secret#preview",
                     "https://sandbaseai.github.io/cli/?model=exa/search&input=1#inspect",
                     "https://sandbaseai.github.io/cli/?model=exa/search&input=1&output=0&output=2#inspect",
                     "https://sandbaseai.github.io/cli/?model=exa/search&input=0&output=0#inspect",
                     "https://sandbaseai.github.io/cli/?client=secret",
                     "https://sandbaseai.github.io/cli/?model=exa/search&token=secret",
                     "https://sandbaseai.github.io/cli/?model=exa/search&shell=cmd&shell=cmd",
                     "https://[broken/cli/?model=exa/search"):
            result = self.invoke("--show", link, "--json")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("secret", result.stderr)
        self.assertIn("ending in :free", self.invoke("--show",
            "https://sandbaseai.github.io/cli/?model=exa/search#inspect", "--free-only").stderr)

    def test_pasted_quoted_ids_and_tools(self):
        for pasted in ('`exa/search`', '"exa/search"', "'exa/search'", "“exa/search”", "‘exa/search’", "「sandbase_exa_search」"):
            with self.subTest(pasted=pasted):
                shown = self.invoke("--show", pasted, "--tool-name")
                self.assertEqual(shown.stdout, "sandbase_exa_search\n", shown.stderr)
                found = self.invoke("--search", pasted, "--json")
                self.assertEqual([row["name"] for row in json.loads(found.stdout)["models"]], ["exa/search"])
        for malformed in ("“exa/search’", "`exa/search` extra", "`sandbase inspect exa/search`"):
            self.assertEqual(self.invoke("--show", malformed, "--tool-name").returncode, 2)

    def test_mcp_tool_names_match_forward_only(self):
        root = self.script.parents[2]
        path = root / "catalog/index.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        name = "demo/v1.2/chat-test:free"
        tool = "sandbase_demo_v1_2_chat_test_free"
        data["models"][0]["name"] = name
        path.write_text(json.dumps(data), encoding="utf-8")
        (root / "missing.json").write_text(json.dumps({"name": name}), encoding="utf-8")
        printed = self.invoke("--show", name, "--tool-name", "--free-only")
        self.assertEqual(printed.stdout, tool + "\n")
        self.assertEqual(printed.stderr, "")
        self.assertEqual(self.invoke("--tool-name").returncode, 2)
        self.assertEqual(self.invoke("--show", name, "--tool-name", "--json").returncode, 2)
        for value in (tool, "sandbase inspect -n " + tool + " -j",
                      "https://sandbaseai.github.io/cli/catalog/#filters=q=demo%2Fv1.2%2Fchat-test%3Afree"):
            self.assertIn(name, self.invoke("--search", value).stdout)
            result = self.invoke("--show", value, "--json", "--free-only")
            self.assertEqual(json.loads(result.stdout)["name"], name)
        data["models"][1]["name"] = "demo/v1_2/chat_test_free"
        path.write_text(json.dumps(data), encoding="utf-8")
        rows = self.invoke("--search", tool).stdout
        for row in data["models"]:
            self.assertIn(row["name"], rows)
        ambiguous = self.invoke("--show", name, "--tool-name")
        self.assertEqual(ambiguous.stdout, "")
        self.assertIn("Ambiguous MCP", ambiguous.stderr)
        result = self.invoke("--show", tool)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Ambiguous MCP", result.stderr)

    def test_quota_sections_keep_a_single_model(self):
        base = "https://sandbaseai.github.io/cli/zh/api-quota/?model=exa%2Fsearch&python=py&shell=cmd&client=codex&lang=go"
        for section in ("main", "eligibility", "remaining", "exhausted", "http-503", "trace-reader", "examples", "chat"):
            result = self.invoke("--show", base + "#" + section, "--tool-name")
            self.assertEqual(result.stdout.strip(), "sandbase_exa_search", result.stderr)
        for link in (base + "#unknown", base + "&model=demo/tool#remaining",
                     base + "&lang=js", base.replace("lang=go", "lang=invalid"),
                     base.replace("api-quota/", "") + "#remaining"):
            self.assertEqual(self.invoke("--show", link, "--tool-name").returncode, 2)

    def test_tool_lookup_and_machine_readable_record(self):
        record = {"name": "exa/search", "input_schema": {"required": ["query"]},
                  "pricing": {"currency": "USD"}, "description": "搜索"}
        (self.script.parents[2] / "missing.json").write_text(json.dumps(record), encoding="utf-8")
        for name in ("exa/search", " sandbase_exa_search ",
                     "https://sandbaseai.github.io/cli/?model=exa%2Fsearch#inspect",
                     "https://sandbaseai.github.io/cli/zh/api-quota/?model=exa%2Fsearch",
                     "https://sandbaseai.github.io/cli/zh/?client=hermes&model=exa%2Fsearch#inspect"):
            result = self.invoke("--show", name, "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), record)
        self.assertIn("exa/search", self.invoke("--search", "sandbase_exa_search").stdout)
        self.assertIn("requires --show", self.invoke("--json").stderr)
        self.assertIn("model ID", self.invoke("--show", "sandbase_unknown").stderr)
        self.assertEqual(self.invoke("--show", "sandbase_exa_search", "--free-only").returncode, 2)
