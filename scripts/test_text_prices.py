import io
import json
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
import runpy
import subprocess
import sys
import unittest
from urllib.parse import quote
from decimal import Decimal

import build_catalog as build

estimate = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["estimate"]


class TextPrices(unittest.TestCase):
    def test_nearest_reachable_tier(self):
        compare = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["tier_comparison"]
        row = {"tiers": [[0, 1, 2], [100, 3, 4], [150, 5, 6]], "context": 200}
        for count in (99, 100):
            self.assertIn("99 input = USD 0.000199, 100 input = USD 0.0005", compare(row, count, 50))
        self.assertIn("150 input = USD 0.00105", compare(row, 149, 50))
        self.assertIn("100 input", compare(row, 149, 51))
        self.assertIsNone(compare(row, 99, 101))
        self.assertIsNone(compare(dict(row, context=None), 99, 50))

    def test_compare(self):
        compare = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["compare"]
        models = {"a": {"tiers": [[0, 1, 1], [100, 5, 5]], "context": 101},
                  "b": {"tiers": [[0, 2, 2]], "context": 100},
                  "c": {"tiers": [[0, 2, 2]], "context": None}}
        self.assertEqual([r[1] for r in compare(models, 99, 1)[0]], ["a", "b", "c"])
        self.assertEqual([r[1] for r in compare(models, 100, 0)[0]], ["b", "c", "a"])
        self.assertEqual(compare(models, 100, 1, "A"), ([(Decimal("0.000505"), "a", 100, 101)], 0))
        self.assertEqual(compare(models, 102, 0)[1], 2)
        with self.assertRaises(ValueError):
            compare(models, 0, 0)

    def test_comparison_previews_only_reachable_next_tier(self):
        main = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["main"]
        row = {"tiers": [[0, 1, 1], [100, 5, 5], [150, 8, 8]], "context": 151}
        data = json.dumps({"generated_at": "test", "models": {"a/b": row}})
        for prompt, output, expected in [(99, 1, "100 input tokens: USD 0.000505"),
                                         (100, 1, "150 input tokens: USD 0.001208"),
                                         (100, 2, None), (150, 1, None)]:
            result = io.StringIO()
            with patch("pathlib.Path.read_text", return_value=data), redirect_stdout(result), patch.object(
                sys, "argv", ["estimate_text.py", "--compare", "--input", str(prompt), "--output", str(output)]
            ):
                main()
            if expected:
                self.assertIn(expected, result.getvalue())
            else:
                self.assertNotIn("next tier", result.getvalue())

    def test_context_recovery_preserves_one_count_when_possible(self):
        hint = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["context_hint"]
        self.assertIn("at least 1 token. With the same input, use at most --output 1.", hint(32000, 31999, 2))
        self.assertIn("--input 31998", hint(32000, 32000, 2))
        self.assertIn("Reduce both", hint(32000, 32001, 32001))

    def test_inspect_command_references(self):
        parse = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["command_reference"]
        for text in ['sandbase inspect --name "a/b:free" -j',
                     "sandbase.cmd inspect --client codex --json --name='a/b:free'",
                     "sandbase inspect \x60\r\n  -na/b:free",
                     "npx.cmd -y @sandbaseai/cli@latest inspect ^\n -n a/b:free",
                     "npx --registry=https://registry.npmjs.org -y @sandbaseai/cli@latest inspect \\\n a/b:free"]:
            self.assertEqual(parse(text), "a/b:free")
        for args in ["--name 'a/b", "-na/b -n c/d", "a/b\nsandbase inspect c/d", "a/b; echo private"]:
            self.assertIsNone(parse("sandbase inspect " + args))

    def test_agent_setup_references(self):
        parse = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["command_reference"]
        for command in ["sandbase llm --model a/b:free",
                        "npx -y @sandbaseai/cli@latest llm opencode --model a/b:free --dry-run",
                        "npx.cmd -y @sandbaseai/cli@latest llm claude --model a/b:free \x60\r\n --dry-run"]:
            self.assertEqual(parse(command), "a/b:free")
        for suffix in ["", " --dry-run --test", " --model c/d --dry-run",
                       " --dry-run; echo private", " --dry-run\nsandbase inspect c/d"]:
            self.assertIsNone(parse("sandbase llm opencode --model a/b" + suffix))

    def test_empty_comparison_recovery(self):
        main = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["main"]
        models = {"a/b": {"context": 100}, "a/c": {"context": 110}, "other/d": {"context": None}}
        data = json.dumps({"generated_at": "test", "models": models})
        for query, hints in [("A/", ["110 tokens", "at least 3 tokens", "--output 11"]), ("private-value", ["--list", "without a filter"])]:
            error = io.StringIO()
            with patch("pathlib.Path.read_text", return_value=data), redirect_stderr(error), patch.object(
                sys, "argv", ["estimate_text.py", "--compare", query, "--input", "99", "--output", "14"]
            ), self.assertRaises(SystemExit) as caught:
                main()
            self.assertEqual(caught.exception.code, 2)
            for hint in hints:
                self.assertIn(hint, error.getvalue())
            self.assertNotIn("private-value", error.getvalue())

    def test_duplicate_options_never_produce_a_price_or_echo_filters(self):
        script = build.ROOT / "examples/python/estimate_text.py"
        for option, args in [
            ("--input", ["a/b", "--input", "100000", "--output", "50", "--input=1"]),
            ("--output", ["a/b", "--input", "100", "--output=0", "--output", "10"]),
            ("--list", ["--list", "--list=private-filter"]),
            ("--compare", ["--compare=private-filter", "--input", "1", "--output", "0", "--compare"]),
        ]:
            with self.subTest(option=option):
                result = subprocess.run([sys.executable, str(script), *args], text=True, capture_output=True, encoding="utf-8")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn(f"Pass {option} only once", result.stderr)
                self.assertNotIn("private-filter", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_offline_breakdown_and_context_recovery(self):
        main = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["main"]
        model = {"tiers": [[0, 1, 2], [100, 1.25, 3.5]], "context": 110}
        data = json.dumps({"generated_at": "2026-12-28", "models": {"a/b": model}})
        for output, subtotal, total in [(0, "0", "0.000125"), (10, "0.000035", "0.00016")]:
            result = io.StringIO()
            with patch("pathlib.Path.read_text", return_value=data), redirect_stdout(result), patch.object(
                sys, "argv", ["estimate_text.py", "a/b", "--input", "100", "--output", str(output)]
            ):
                main()
            lines = result.getvalue().splitlines()
            self.assertIn("Input cost: USD 0.000125", lines)
            self.assertIn("Output cost: USD " + subtotal, lines)
            self.assertIn("Estimated text cost: USD " + total, lines)
        with self.assertRaisesRegex(ValueError, r"at least 1 token\."):
            estimate(model, 100, 11)
        with self.assertRaisesRegex(ValueError, r"at least 15 tokens\."):
            estimate(model, 105, 20)

    def test_offline_estimate_context(self):
        main = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["main"]
        models = {"a/b:free": {"tiers": [[0, 0, 0]]}, "a/b": {"tiers": [[0, 1, 2]], "context": 100}}
        data = json.dumps({"generated_at": "2026-12-28", "models": models})
        for args in (["a/b:free"], ["a/b"], ["--compare"]):
            output = io.StringIO()
            with patch("pathlib.Path.read_text", return_value=data), redirect_stdout(output), patch.object(
                sys, "argv", ["estimate_text.py", *args, "--input", "91", "--output", "0"]
            ):
                main()
            result = output.getvalue().lower()
            self.assertIn("tokens per request · input 91 · output 0", result)
            self.assertEqual("verify free eligibility" in result, args != ["a/b"])
            self.assertEqual("context limit unknown" in result, args == ["a/b:free"])

    def test_copied_ids_and_suggestions_do_not_change_pricing(self):
        main = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["main"]
        models = {"demo/chat-model": {"tiers": [[0, 1, 2]]}, "demo/chat-model:free": {"tiers": [[0, 0, 0]]}}
        data = json.dumps({"generated_at": "2026-12-28", "models": models})

        def invoke(value, valid):
            output, error = io.StringIO(), io.StringIO()
            with patch("pathlib.Path.read_text", return_value=data), redirect_stdout(output), redirect_stderr(error), patch.object(
                sys, "argv", ["estimate_text.py", value, "--input", "100", "--output", "10"]
            ):
                if valid:
                    main()
                    return output.getvalue()
                with self.assertRaises(SystemExit) as exc:
                    main()
                self.assertEqual(exc.exception.code, 2)
                self.assertEqual(output.getvalue(), "")
                return error.getvalue()

        for name in models:
            for copied in (" “" + name + "” ", "`" + name + "`", "「" + name + "」"):
                self.assertEqual(invoke(copied, True), invoke(name, True))
            for typo in (name.split("/")[1], name.replace("model", "modl")):
                self.assertIn("Did you mean " + name + "?", invoke(typo, False))
        for prefix in ("sandbase inspect", "npx.cmd -y @sandbaseai/cli@latest inspect",
                       "python3 examples/python/import_catalog.py --show", "py -3 examples/python/import_catalog.py --show"):
            command = prefix + " demo/chat-model:free --json"
            self.assertEqual(invoke(command, True), invoke("demo/chat-model:free", True))
            self.assertNotIn("private-value", invoke(command + "; echo private-value", False))
        for command in ("sandbase inspect demo/chat-model:free --client codex",
                        "sandbase.cmd inspect --client=cursor demo/chat-model:free",
                        "npx.cmd -y @sandbaseai/cli@latest inspect demo/chat-model:free --json --client minimax-code"):
            self.assertEqual(invoke(command, True), invoke("demo/chat-model:free", True))
            for suffix in (" --client cursor", " && echo private-value"):
                self.assertNotIn("private-value", invoke(command + suffix, False))
        invoke("python3 examples/python/import_catalog.py --show demo/chat-model:free --client codex", False)
        self.assertNotIn("private-value", invoke("private-value", False))
        self.assertNotIn("demo/chat-model?", invoke("demo/chat-model:free:free", False))
        free = "demo/chat-model:free"
        self.assertNotIn("Same token counts", invoke(free, True))
        for limit in (109, 110):
            models["demo/chat-model"]["context"] = limit
            data = json.dumps({"generated_at": "2026-12-28", "models": models})
            result = invoke(free, True)
            self.assertIn("Estimated text cost: USD 0", result)
            self.assertEqual("Same token counts" in result, limit == 110)
        self.assertIn("demo/chat-model would cost about USD 0.00012", result)

    def test_catalog_only_id_offers_offline_lookup(self):
        script = build.ROOT / "examples/python/estimate_text.py"
        for value in ("exa/search", "sandbase inspect exa/search", "unknown/private-value"):
            result = subprocess.run([sys.executable, str(script), value, "--input", "10", "--output", "0"],
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("private-value", result.stderr)
            self.assertEqual("import_catalog.py --show exa/search --json" in result.stderr, "exa/search" in value)

    def test_pasted_token_groups_match_plain_counts(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py")]
        for options in (["alibaba/qwen3.7-flash"], ["--compare", "qwen"]):
            def run(prompt, output):
                return subprocess.run(command + options + ["--input", prompt, "--output", output],
                                      capture_output=True, text=True, encoding="utf-8")
            plain = run("32000", "1000")
            self.assertEqual(plain.returncode, 0, plain.stderr)
            for separator in (",", "，", " ", "\u00a0", "\u202f"):
                actual = run(f"３２{separator}０００", f"1{separator}000")
                self.assertEqual(actual.stdout, plain.stdout)
                self.assertEqual(actual.returncode, 0, actual.stderr)
            self.assertEqual(run("000032000", "000001000").stdout, plain.stdout)
            for value in ("1_2", "+1000", "00000000001", "-0"):
                for result in (run(value, "0"), run("1", value)):
                    self.assertEqual(result.returncode, 2, value)
                    self.assertFalse(result.stdout)
            for invalid in ("32K", "32,00", "32.000", "1,000 000", "0,100", "3.2万"):
                bad = run(invalid, "0")
                self.assertEqual(bad.returncode, 2)
                self.assertFalse(bad.stdout)

    def test_invalid_option_values_stay_private(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py")]
        for flag in ("--input", "--output", "--key", "--in"):
            result = subprocess.run(command + [flag, "synthetic-private-value"], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("synthetic-private-value", result.stdout + result.stderr)
            self.assertIn("--help", result.stderr)
            if flag in ("--input", "--output"):
                self.assertIn("for example " + flag, result.stderr)

    def test_store_links_select_the_exact_text_model(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py")]
        def run(model):
            return subprocess.run(command + [model, "--input", "1000", "--output", "200"],
                                  capture_output=True, text=True, encoding="utf-8")
        for suffix in ("", "-1214"):
            name = "deepseek/deepseek-v4.1-flash" + suffix
            for slug, model in [(name, name), (name + "-free", name + ":free")]:
                result = run("https://www.sandbase.ai/models/" + slug)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, run(model).stdout)
                path = model.replace(":", "~3A")
                for url in (f"https://github.com/sandbaseai/sandbase/blob/main/docs/models/{path}.md#call-it",
                            f"docs/models/{path}.md", f"catalog/models/{path}.json",
                            f"./docs/models/{path}.md", f"catalog\\models\\{path}.json",
                            f"https://raw.githubusercontent.com/sandbaseai/sandbase/refs/heads/main/catalog/models/{path}.json"):
                    self.assertEqual(run(url).stdout, result.stdout)
        self.assertNotEqual(run("https://github.com/other/sandbase/blob/main/docs/models/" + name + ".md").returncode, 0)
        self.assertNotEqual(run("https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-12").returncode, 0)

    def test_catalog_links_keep_exact_variant_and_counts(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py")]
        flags = ["--input", "32000", "--output", "0"]
        for lang in ("", "zh/"):
            base = "https://sandbaseai.github.io/cli/" + lang + "catalog/"
            for suffix in ("", ":free"):
                name = "deepseek/deepseek-v4.1-flash" + suffix
                expected = subprocess.check_output(command + [name] + flags)
                for key in (name, build.tool_name(name)):
                    fragment = "#filters=q=" + quote(key, safe="")
                    self.assertEqual(subprocess.check_output(command + [base + fragment] + flags), expected)
                    link = base + "?input=32000&output=0&client=codex" + fragment
                    self.assertEqual(subprocess.check_output(command + [link]), expected)
            for bad in (link + "&free=1", link + "&q=other", link.replace("output=0", "input=0"),
                        link.replace("input=32000", "model=demo"), base + "#filters=q=deepseek"):
                self.assertEqual(subprocess.run(command + [bad], capture_output=True).returncode, 2)
            self.assertEqual(subprocess.run(command + [link] + flags, capture_output=True).returncode, 2)

    def test_inspection_round_trip(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py")]
        name = next(iter(json.loads((build.ROOT / "catalog/text-prices.json").read_text(encoding="utf-8"))["models"]))
        expected = subprocess.check_output(command + [name, "--input", "1000", "--output", "0"], text=True, encoding="utf-8")
        for locale in ("", "zh/"):
            url = ("https://sandbaseai.github.io/cli/" + locale + "?model=" + quote(name, safe="")
                   + "&input=1000&output=0&python=py&shell=cmd&client=codex&lang=go#inspect")
            self.assertEqual(subprocess.check_output(command + [url], text=True, encoding="utf-8"), expected)
            for bad in (url.replace("#inspect", "#preview"), url.replace("&output=0", ""),
                        url.replace("&input=1000", "&input=0"), url.replace("&shell=cmd", "&input=5"),
                        url.replace("&python=py", "&extra=secret"), url.replace("#inspect", "#inspect&compare")):
                result = subprocess.run(command + [bad], capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertNotIn("secret", result.stderr)

    def test_shared_links(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py")]
        name = next(iter(json.loads((build.ROOT / "catalog/text-prices.json").read_text(encoding="utf-8"))["models"]))
        base = "https://sandbaseai.github.io/cli/"
        for locale in ("", "zh/"):
            url = base + locale + "text-cost/?input=10&output=0"
            for suffix, options in [
                ("&model=" + name + "#filter=" + name.split("/")[0].upper(), [name]),
                ("&model=" + name + "&python=py&shell=cmd&client=cursor&lang=js", [name]),
                ("&python=py&client=claude-code#compare", ["--compare"]),
                ("&model=" + name, [name]), ("#compare", ["--compare"]),
                ("&model=" + name + "#compare&filter=" + name.replace("/", "%2F"), ["--compare", name])]:
                actual = subprocess.check_output(command + [url + suffix], text=True, encoding="utf-8")
                expected = subprocess.check_output(command + options + ["--input", "10", "--output", "0"], text=True, encoding="utf-8")
                self.assertEqual(actual, expected)
        old = subprocess.run(command + [url + "#compare&catalog=2020-01-01T00%3A00%3A00Z"], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(old.returncode, 0)
        self.assertIn("Snapshot changed", old.stderr)
        for bad in [url + "&lang=go&lang=js#compare", url + "&lang=invalid#compare",
                    url + "&shell=bash#compare", url + "&python=py&python=py#compare",
                    url + "&client=bad%2Fid#compare", url + "&model=" + name + "#filter=unrelated-private", url + "&input=20#compare", url + "&model=private%E7%BD", url + "&model=private%2",
                    url.replace("&output=0", "") + "#compare", url.replace("10", "1e2") + "#compare", url.replace("10", "1%2C000") + "#compare", url + "&key=secret#compare", url + "#compare&filter=a&filter=b", url + "#compare&filter=", url + "#compare&fitler=free",
                    url.replace("github.io", "example.org") + "#compare", url + "#compare&filter=%0Asecret",
                    url + "#compare&catalog=bad", "https://[broken"]:
            result = subprocess.run(command + [bad], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertNotIn("secret", result.stderr)
            self.assertNotIn("private", result.stderr)
            self.assertIn("once each", result.stderr)

    def test_list_prices(self):
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py"), "--list"]
        ids = sorted(json.loads((build.ROOT / "catalog/text-prices.json").read_text(encoding="utf-8"))["models"])
        self.assertEqual(subprocess.check_output(command, text=True, encoding="utf-8").splitlines(), ids)
        query = ids[0].split("/")[0].upper()
        self.assertEqual(subprocess.check_output(command + [query], text=True, encoding="utf-8").splitlines(),
                         [name for name in ids if query.lower() in name.lower()])
        for extra in [["no-such-model!"], ["--output", "0"]]:
            result = subprocess.run(command + extra, capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)

    def test_tool_prices_exclude_collisions_outside_text_models(self):
        self.assertEqual(build.text_tools(["a/b-c", "a/b_c", "a/b:free"], ["a/b-c", "a/b:free"]),
                         {"sandbase_a_b_free": "a/b:free"})
        command = [sys.executable, str(build.ROOT / "examples/python/estimate_text.py"),
                   "--input", "1000", "--output", "200"]
        for suffix in ("", ":free"):
            name = "deepseek/deepseek-v4.1-flash" + suffix
            expected = subprocess.check_output(command + [name])
            for prefix in ("", "sandbase inspect "):
                self.assertEqual(subprocess.check_output(command + [prefix + build.tool_name(name)]), expected)
        result = subprocess.run(command + ["sandbase_exa_search"], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)

    def test_snapshot_matches_published_records(self):
        table = json.loads((build.ROOT / "catalog/text-prices.json").read_text(encoding="utf-8"))
        index = json.loads((build.ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        self.assertEqual(table["generated_at"], index["generated_at"])
        expected = {}
        for row in index["models"]:
            if row["type"] != "llm" or row.get("status") == "coming_soon":
                continue
            record = json.loads((build.ROOT / row["record"]).read_text(encoding="utf-8"))
            tiers = build.text_rates(record["pricing"])
            self.assertEqual(row["price"].get("text_tiers"), tiers if len(tiers) > 1 else None)
            self.assertEqual(build.catalog_price(record), row["price"])
            doc = row["record"].replace("catalog/models/", "docs/models/").removesuffix(".json") + ".md"
            page = (build.ROOT / doc).read_text(encoding="utf-8")
            if tiers:
                expected[row["name"]] = {"context": record.get("context_length"), "tiers": tiers, "doc": doc}
                self.assertIn("## Call it", page)
                for lang in ("", "zh/"):
                    link = f"https://sandbaseai.github.io/cli/{lang}text-cost/?model={quote(row['name'], safe='')}&input=1000&output=200"
                    self.assertIn(link, page)
            else:
                self.assertNotIn("/text-cost/?model=", page)
        self.assertEqual(table["models"], expected)
        self.assertEqual(table["tools"], build.text_tools([r["name"] for r in index["models"]], expected))

    def test_reader_rejects_mixed_thresholds_and_rates(self):
        check = runpy.run_path(str(build.ROOT / "examples/python/import_catalog.py"))["check_record"]
        index = json.loads((build.ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        row = next(r for r in index["models"] if "text_tiers" in r["price"])
        record = json.loads((build.ROOT / row["record"]).read_text(encoding="utf-8"))
        check(index, row, record)
        for column in range(3):
            tiers = [tier[:] for tier in row["price"]["text_tiers"]]
            tiers[1][column] += 1
            with self.assertRaisesRegex(ValueError, "tier mismatch"):
                check(index, dict(row, price=dict(row["price"], text_tiers=tiers)), record)
        row["price"].pop("text_tiers")
        with self.assertRaisesRegex(ValueError, "tier mismatch"):
            check(index, row, record)

    def test_tier_boundaries_and_cost(self):
        price = {"currency": "USD", "model": "per_token", "per_million_tokens": {"input": 1, "output": 2}}
        model = {"context": 1000}
        for op, lower in [(">", 101), (">=", 100)]:
            price["formula"] = (f"usage.prompt_tokens {op} 100 ? (usage.prompt_tokens * 3 / 1000000 + "
                                "usage.completion_tokens * 4 / 1000000) : "
                                "(usage.prompt_tokens * 1 / 1000000 + usage.completion_tokens * 2 / 1000000)")
            model["tiers"] = build.text_rates(price)
            self.assertEqual(estimate(model, lower - 1, 1)[0], 0)
            self.assertEqual(estimate(model, lower, 1)[0], lower)
            self.assertEqual(estimate(model, 200, 50)[3], Decimal("0.0008"))
        with self.assertRaises(ValueError):
            estimate(model, 999, 2)
        with self.assertRaises(ValueError):
            estimate(model, -1, 2)
        price["formula"] += " + 0.01"
        self.assertEqual(build.text_rates(price), [])
        self.assertEqual(build.text_rates({"model": "unknown"}), [])
