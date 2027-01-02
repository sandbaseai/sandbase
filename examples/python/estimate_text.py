"""Estimate uncached text costs from the local snapshot. No API key or network."""
import argparse
import json
import re
import sys
from datetime import datetime
from decimal import Decimal
from difflib import get_close_matches
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

TABLE = Path(__file__).resolve().parents[2] / "catalog/text-prices.json"


def command_reference(text):
    """Read one model or tool argument as text. Never execute a pasted command."""
    text = re.sub(r"[ \t][\\^\x60]\r?\n[ \t]*", " ", text)
    offline = re.fullmatch(r"(?:python3|py -3) examples/python/import_catalog\.py --show "
                           r"([A-Za-z0-9][A-Za-z0-9._:/-]*)(?: --json)?", text)
    if offline:
        return offline[1]
    cli = re.fullmatch(
        r"(?:sandbase(?:\.cmd)?|npx(?:\.cmd)? (?:--registry=https://registry\.npmjs\.org )?"
        r"-y @sandbaseai/cli@latest)[ \t]+([^\r\n]+)", text)
    if not cli:
        return None
    command = cli[1]
    agent = re.fullmatch(r"llm[ \t]+--model[ \t]+([A-Za-z0-9][A-Za-z0-9._:/-]*)", command)
    preview = re.fullmatch(r"llm[ \t]+[a-z0-9-]+[ \t]+--model[ \t]+"
                           r"([A-Za-z0-9][A-Za-z0-9._:/-]*)[ \t]+--dry-run", command)
    if agent or preview:
        return (agent or preview)[1]
    inspect = re.fullmatch(r"inspect([ \t].+)", command)
    if not inspect:
        return None
    args = re.sub(r"[ \t]--client(?:=|[ \t]+)[a-z0-9][a-z0-9-]{0,47}(?=[ \t]|$)", "", inspect[1], count=1)
    match = re.fullmatch(
        r"[ \t]+(?:(?:--json|-j)[ \t]+)?(?:--name(?:[ \t]+|=)|-n[ \t]*)?"
        r"""(["']?)([A-Za-z0-9][A-Za-z0-9._:/-]*)\1(?:[ \t]+(?:--json|-j))?""", args.rstrip())
    return match[2] if match else None


def validate_counts(prompt, completion):
    if not 1 <= prompt <= 100000000 or not 0 <= completion <= 100000000:
        raise ValueError("Use 1–100000000 input tokens and 0–100000000 output tokens.")


def context_hint(limit, prompt, completion):
    excess = prompt + completion - limit
    hint = f"Reduce the combined count by at least {excess} token{'s' if excess != 1 else ''}."
    if prompt < limit:
        return hint + f" With the same input, use at most --output {limit - prompt}."
    if completion < limit:
        return hint + f" With the same output, use at most --input {limit - completion}."
    return hint + " Reduce both counts to leave room for input and output."


def breakdown(model, prompt, completion):
    validate_counts(prompt, completion)
    if model.get("context") and prompt + completion > model["context"]:
        raise ValueError(f"Input plus output exceeds the catalog context of {model['context']} tokens. "
                         + context_hint(model["context"], prompt, completion))
    threshold, incoming, outgoing = next(t for t in reversed(model["tiers"]) if prompt >= t[0])
    input_micro = prompt * Decimal(str(incoming))
    output_micro = completion * Decimal(str(outgoing))
    total = (input_micro + output_micro) / 1000000
    return threshold, incoming, outgoing, total, input_micro / 1000000, output_micro / 1000000


def estimate(model, prompt, completion):
    return breakdown(model, prompt, completion)[:4]


def reachable_tiers(model, completion):
    if not model.get("context"):
        return []
    limit = min(100000000, model["context"] - completion)
    return [tier[0] for tier in model["tiers"] if 1 < tier[0] <= limit]


def tier_comparison(model, prompt, completion):
    """Compare whole requests across the nearest reachable input tier."""
    starts = reachable_tiers(model, completion)
    start = min(starts, key=lambda count: abs(count - prompt), default=None)
    if start is None:
        return None
    before = estimate(model, start - 1, completion)[3]
    after = estimate(model, start, completion)[3]
    return (f"Tier comparison with {completion:,} output tokens: "
            f"{start - 1:,} input = USD {before.normalize():f}, {start:,} input = USD {after.normalize():f}")


def compare(models, prompt, completion, query=""):
    validate_counts(prompt, completion)
    rows = []
    excluded = 0
    for name, model in models.items():
        if query.strip().casefold() not in name.casefold():
            continue
        if model.get("context") and prompt + completion > model["context"]:
            excluded += 1
            continue
        threshold, _, _, total = estimate(model, prompt, completion)
        rows.append((total, name, threshold, model.get("context")))
    return sorted(rows), excluded


TOOL_NAME = re.compile(r"sandbase_[a-z0-9]+(?:_[a-z0-9]+)*")


def parse_link(link, supplied_counts=(None, None)):
    """Read a public calculator or inspection link locally. Never request or echo the URL."""
    url = urlsplit(link.strip())
    if url.scheme != "https" or url.netloc != "sandbaseai.github.io":
        raise ValueError
    inspection = url.path in ("/cli/", "/cli/zh/") and url.fragment == "inspect"
    catalog = url.path in ("/cli/catalog/", "/cli/zh/catalog/")
    if not catalog and not inspection and url.path not in ("/cli/text-cost/", "/cli/zh/text-cost/"):
        raise ValueError

    def fields(value, allowed):
        if re.search(r"%(?![0-9A-Fa-f]{2})", value):
            raise ValueError
        pairs = parse_qsl(value, keep_blank_values=True, max_num_fields=len(allowed), errors="strict")
        if len(dict(pairs)) != len(pairs) or any(key not in allowed for key, _ in pairs):
            raise ValueError
        return dict(pairs)

    query = fields(url.query, {"model", "input", "output", "python", "shell", "client", "lang"})
    # Locale links may include setup preferences. They never affect the estimate.
    if (query.get("python", "py") != "py" or query.get("shell", "cmd") != "cmd"
            or query.get("lang", "python") not in ("python", "js", "go")
            or not re.fullmatch(r"[a-z0-9-]{1,48}", query.get("client", "default"))):
        raise ValueError
    if catalog:
        # A directory search can have several results. Only accept a single exact ID or tool.
        match = re.fullmatch(r"filters=q=([A-Za-z0-9._:/%-]+)", url.fragment)
        if not match or "model" in query:
            raise ValueError
        name = unquote(match[1], errors="strict")
        if len(name) > 160 or not (TOOL_NAME.fullmatch(name) or re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._:/-]+", name)):
            raise ValueError
        query["model"] = name
        if not ({"input", "output"} & query.keys()):
            if None in supplied_counts:
                raise ValueError
            validate_counts(*supplied_counts)
            return name, None, *supplied_counts, None
    if supplied_counts != (None, None):
        raise ValueError
    fragment = {} if inspection or catalog else fields(url.fragment, {"compare", "filter", "catalog"})
    if not all(re.fullmatch(r"[0-9]{1,9}", query.get(key, "")) for key in ("input", "output")):
        raise ValueError
    prompt, completion = int(query["input"]), int(query["output"])
    validate_counts(prompt, completion)
    stamp = fragment.get("catalog")
    if stamp is not None:
        datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
    term = fragment.get("filter", "")
    if "filter" in fragment and not re.fullmatch(r"[A-Za-z0-9._:/-]{1,160}", term):
        raise ValueError
    if "compare" in fragment:
        if fragment["compare"]:
            raise ValueError
        return None, term, prompt, completion, stamp
    if not query.get("model") or term.lower() not in query["model"].lower():
        raise ValueError
    return query["model"], None, prompt, completion, stamp


def token_count(raw):
    """Accept pasted calculator counts without guessing at decimal separators."""
    text = raw.strip().translate(str.maketrans("０１２３４５６７８９", "0123456789"))
    grouped = re.fullmatch(r"[1-9][0-9]{0,2}([,， \u00a0\u202f])[0-9]{3}(?:\1[0-9]{3})*", text)
    if grouped:
        text = text.replace(grouped[1], "")
    # Python int() also accepts signs and underscores such as 1_2.
    if not re.fullmatch(r"[0-9]{1,9}", text):
        raise ValueError
    return int(text)


class SingleValue(argparse.Action):
    """Reject repeated values instead of silently changing an estimate."""

    def __call__(self, parser, namespace, values, option_string=None):
        if getattr(namespace, self.dest) is not None:
            parser.error(f"Pass {option_string} only once. Remove the duplicate option.")
        setattr(namespace, self.dest, values)


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False, exit_on_error=False)
    parser.add_argument("model", nargs="?", help="exact model ID or MCP tool name, quoted inspect, llm setup or offline lookup command, or store or Sandbase GitHub record URL with token counts, or a quoted catalog, calculator or CLI inspection link with counts")
    parser.add_argument("--input", action=SingleValue, type=token_count, help='uncached text input tokens, e.g. 32000 or "32,000"')
    parser.add_argument("--output", action=SingleValue, type=token_count, help='text output tokens, e.g. 1000 or "1,000"')
    parser.add_argument("--list", action=SingleValue, nargs="?", const="", metavar="FILTER",
                        help="list supported IDs, optionally matching part of a name (case insensitive)")
    parser.add_argument("--compare", action=SingleValue, nargs="?", const="", metavar="FILTER",
                        help="rank matching models by estimated USD for these token counts")
    try:
        args, unknown = parser.parse_known_args()
    except argparse.ArgumentError as exc:
        hints = {
            "--input": "Provide a whole input token count, for example --input 1000.",
            "--output": "Provide a whole output token count, for example --output 200.",
        }
        parser.error(hints.get(exc.argument_name, "Invalid arguments.") + " See --help.")
    if unknown:
        parser.error("Unknown argument. Use full option names and quote calculator links. See --help.")
    stamp = None
    value = (args.model or "").strip()
    record_path = value.replace("\\", "/").removeprefix("./")
    if re.fullmatch(r"(?:docs/models/[^\s?#\\]+\.md|catalog/models/[^\s?#\\]+\.json)", record_path):
        value = "https://github.com/sandbaseai/sandbase/blob/main/" + record_path
    reference = command_reference(value)
    if reference:
        args.model = value = reference
    doc = re.fullmatch(
        r"https://(?:github\.com/sandbaseai/sandbase/blob/|raw\.githubusercontent\.com/sandbaseai/sandbase/(?:refs/heads/)?)"
        r"(?:main|[0-9a-fA-F]{40})/(?:docs/models/([^\s?#\\]+)\.md|catalog/models/([^\s?#\\]+)\.json)(?:\?plain=1)?(?:#[^\s]*)?",
        value,
    )
    store = re.fullmatch(r"https://www\.sandbase\.ai/(models?|apis)/([^\s?#\\]+?)/?(?:#[^\s]*)?", value)
    if store:
        args.model = unquote(store[2])
        if store[1] == "models" and re.fullmatch(r"deepseek/deepseek-v4\.1-flash(?:-1214)?-free", args.model):
            args.model = args.model[:-5] + ":free"
    elif doc:
        path = unquote(doc[1] or doc[2])
        args.model = re.sub(r"~([0-9A-F]{2})", lambda match: chr(int(match[1], 16)), path)
    elif args.model and "://" in args.model:
        if args.compare is not None or args.list is not None:
            parser.error("Use a calculator link by itself without other options.")
        try:
            args.model, args.compare, args.input, args.output, stamp = parse_link(args.model, (args.input, args.output))
        except ValueError:
            parser.error("Quote the full link. For a catalog link, use one exact model ID or MCP tool name. Supply input and output once each, in the link or as --input and --output for a catalog ID.")
    counts = (args.model, args.input, args.output)
    if args.list is not None:
        if args.compare is not None or any(value is not None for value in counts):
            parser.error("Use --list separately from a cost estimate.")
    elif args.compare is not None:
        if args.model is not None or args.input is None or args.output is None:
            parser.error("Use --compare [FILTER] --input N --output N without a positional model.")
    elif None in counts:
        parser.error("Provide MODEL --input N --output N, or use --list to find a model.")
    try:
        table = json.loads(TABLE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        parser.error("Cannot read catalog/text-prices.json. Use a complete SandBase checkout.")
    if stamp and stamp != table["generated_at"]:
        print(f"Snapshot changed. Link: {stamp}. Using local prices from {table['generated_at']}.", file=sys.stderr)
    if args.list is not None:
        query = args.list.strip().casefold()
        matches = [name for name in sorted(table["models"]) if query in name.casefold()]
        if not matches:
            parser.error("No matching text prices. Run --list without a filter for all supported IDs.")
        for name in matches:
            print(name)
        return
    usage = f"Tokens per request · input {args.input} · output {args.output}"
    if args.compare is not None:
        try:
            rows, excluded = compare(table["models"], args.input, args.output, args.compare)
        except ValueError as exc:
            parser.error(str(exc))
        if not rows:
            if not excluded:
                parser.error("No matching text prices. Use --list to find IDs or retry --compare without a filter.")
            query = args.compare.strip().casefold()
            limit = max(model["context"] for name, model in table["models"].items() if query in name.casefold())
            parser.error(f"All matches exceed their context limits. Largest matching context: {limit} tokens. "
                         + context_hint(limit, args.input, args.output))
        print(f"Uncached text · {table['generated_at']} · {len(rows)} estimates · {excluded} over context")
        print(usage)
        print("USD per request | model | input tier from (tokens)")
        for total, name, threshold, context in rows:
            note = " · context unknown" if not context else ""
            if name.endswith(":free"):
                note += " · verify free eligibility"
            model = table["models"][name]
            start = next((n for n in reachable_tiers(model, args.output) if n > args.input), None)
            if start is not None:
                projected = estimate(model, start, args.output)[3]
                note += f" · next tier at {start:,} input tokens: USD {projected.normalize():f} total"
            print(f"{total:f} | {name} | {threshold}{note}")
        print("Excludes cache, images, separate reasoning charges and account adjustments. Verify current prices.")
        return
    name = args.model.strip()
    if len(name) > 2 and name[0] + name[-1] in ('``', '""', "''", "“”", "‘’", "「」"):
        name = name[1:-1]
    if TOOL_NAME.fullmatch(name):
        name = table.get("tools", {}).get(name)
        if not isinstance(name, str) or name not in table["models"]:
            parser.error("No unique text price for this MCP tool. Search the full catalog with import_catalog.py --search or use --list for text models.")
    model = table["models"].get(name)
    if not model:
        hint = "No supported text price."
        if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]{2,159}", name):
            if "/" in name:
                try:
                    catalog = json.loads(TABLE.with_name("index.json").read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    catalog = {}
                if isinstance(catalog, dict) and isinstance(catalog.get("models"), list) and any(
                    isinstance(row, dict) and row.get("name") == name for row in catalog["models"]
                ):
                    parser.error(hint + " Check the catalog record offline from the repository root: "
                                 f"python3 examples/python/import_catalog.py --show {name} --json")
            # Never substitute a paid listing for a requested free one or vice versa.
            query = name.casefold()
            candidates = sorted(key for key in table["models"]
                                if key.endswith(":free") == query.endswith(":free"))
            matches = [key for key in candidates if key.split("/", 1)[-1].casefold() == query]
            if not matches:
                matches = get_close_matches(query, candidates, n=3, cutoff=0.9)
            if matches:
                hint += " Did you mean " + ", ".join(matches[:3]) + "?"
        parser.error(hint + " Use --list to find the exact model ID and verify current pricing.")
    try:
        threshold, incoming, outgoing, total, input_cost, output_cost = breakdown(model, args.input, args.output)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{name} · {table['generated_at']}")
    print(usage)
    print(f"From {threshold} input tokens · USD per million tokens: input {incoming}, output {outgoing}")
    print(f"Input cost: USD {input_cost.normalize():f}")
    print(f"Output cost: USD {output_cost.normalize():f}")
    print(f"Estimated text cost: USD {total:f}")
    boundary = tier_comparison(model, args.input, args.output)
    if boundary:
        print(boundary)
    if not model.get("context"):
        print("Context limit unknown. Check the model limit before sending this request.")
    if name.endswith(":free"):
        print("Verify free eligibility and usage limits before calling. This offline estimate cannot check your account.")
        paired = name[:-5]
        paid = table["models"].get(paired)
        if paid and paid.get("context") and args.input + args.output <= paid["context"]:
            _, incoming, outgoing, amount = estimate(paid, args.input, args.output)
            if incoming > 0 or outgoing > 0:
                print(f"Same token counts on {paired} would cost about USD {amount:f}")
    print("Excludes cache, images, separate reasoning charges and account adjustments. Verify current prices.")


if __name__ == "__main__":
    main()
