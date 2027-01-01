"""Check one local catalog example without executing it or calling the API."""
import argparse
import json
import os
import re
import runpy
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def resolve(name, rows):
    for row in rows:
        if row["name"] == name:
            return row
    # Match import_catalog.tool_name, including collisions.
    if re.fullmatch(r"sandbase_[a-z0-9]+(?:_[a-z0-9]+)*", name):
        matches = [row for row in rows
                   if "sandbase_" + re.sub(r"[^a-z0-9]+", "_", row["name"].lower()).rstrip("_") == name]
        if len(matches) > 1:
            raise ValueError("Ambiguous MCP tool name. Use the exact catalog ID instead.")
        if matches:
            return matches[0]
        raise ValueError("Unknown MCP tool name. Use import_catalog.py --search to find an exact ID.")
    raise ValueError("Unknown catalog ID. Use import_catalog.py --search to find an exact ID.")


def lookup(name):
    index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8-sig"))
    catalog = runpy.run_path(str(Path(__file__).resolve().with_name("import_catalog.py")))
    catalog["validate_index"](index)
    name = name.strip()
    if not re.fullmatch(r"[A-Za-z0-9._:/-]+", name) or name.startswith(("https://", "./", "docs/models/", "catalog/models/")):
        # Under -I, load only our sibling parser. Never fetch or execute pasted input.
        parse = catalog["inspection_query"]
        name = parse(name)
    return resolve(name, index["models"])


def snippet(name, language):
    return read_example(lookup(name), language)


def read_example(row, language):
    record = row.get("record")
    if not isinstance(record, str) or not record:
        raise ValueError("Missing model record path. Extract a complete SandBase snapshot.")
    relative = Path(record).relative_to("catalog/models").with_suffix(".md")
    base = (ROOT / "docs/models").resolve()
    path = (base / relative).resolve()
    if not path.is_relative_to(base):
        raise ValueError("Invalid catalog record path.")
    text = path.read_text(encoding="utf-8")
    # Generated pages identify the model in the first paragraph after the title.
    if not text.partition("\n\n")[2].startswith(f"`{row['name']}` · "):
        raise ValueError("Model ID mismatch. Use docs/models and catalog/index.json from the same snapshot.")
    if (row.get("status") == "coming_soon" or "coming-soon" in (row.get("tags") or [])
            or "**Coming soon.**" in text.split("\n## ", 1)[0]):
        message = "Coming soon. This model has no call example in this snapshot."
        prefix = row["name"].partition("/")[0]
        if re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", prefix):
            launcher = "py -3" if os.name == "nt" else "python3"
            message += f" Browse related IDs with {launcher} -I examples/python/import_catalog.py --search {prefix}/"
            if row.get("type") in ("api", "llm", "image", "video", "embedding", "audio"):
                message += " --type " + row["type"]
        raise ValueError(message)
    section = text.partition("\n## Call it\n")[2].split("\n## ", 1)[0]
    fence = "```"
    code, end, _ = section.partition("\n" + fence + language + "\n")[2].partition("\n" + fence)
    if not end or not code.strip():
        raise ValueError("No matching example in this record. Check the local catalog snapshot.")
    return code + "\n"


def check(code, language):
    if language == "python":
        compile(code, "<catalog example>", "exec")
        return
    if language == "js":
        subprocess.run(["node", "--input-type=module", "--check"], input=code.encode(),
                       env={**os.environ, "NODE_OPTIONS": ""}, check=True)
        return
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "example.go"
        source.write_text(code, encoding="utf-8")
        env = dict(os.environ, GOPROXY="off", GOTOOLCHAIN="local", GOWORK="off", GOFLAGS="")
        subprocess.run(["go", "vet", str(source)], cwd=ROOT / "sdk/go", env=env, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", nargs="?", default="exa/search", help="catalog ID, MCP tool name, quoted model link or inspect command (default: exa/search)")
    parser.add_argument("--language", choices=("python", "js", "go"), default="python",
                        help="Python syntax (default), JavaScript syntax with Node.js, or Go vet")
    args = parser.parse_args()
    try:
        row = lookup(args.model)
        check(read_example(row, args.language), args.language)
    except FileNotFoundError as error:
        parser.error(f"Missing {error.filename}. Check the extracted repository and language tools.")
    except (ValueError, OSError, SyntaxError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    print(f"OK · {row['name']} · {args.language} · static check only")


if __name__ == "__main__":
    main()
