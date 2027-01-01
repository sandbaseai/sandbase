"""Exercise SDK and catalog snippets against loopback after building the JS SDK."""
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SDK = Path(__file__).resolve().parents[1] / "sdk"
KEY = "local-sdk-example-only"


class Models(BaseHTTPRequestHandler):
    def do_GET(self):
        self.server.requests.append((self.command, self.path, self.headers.get("Authorization")))
        self.send_response(self.server.status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"data":[{"id":"one"},{"id":"two"}]}' if self.server.status == 200
                         else b'{"error":"fixture-private-detail"}')

    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.requests.append((self.command, self.path, self.headers.get("Authorization"), payload))
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        if self.path == "/v1/run":
            self.wfile.write(b'{"id":"local","status":"completed","output":"local-search-result"}')
        else:
            self.wfile.write(b'{"data":[{"embedding":[0.125,0.75]}]}')

    def log_message(self, *args):
        pass


def binary_path(directory, name, *, os_name=None):
    suffix = ".exe" if (os.name if os_name is None else os_name) == "nt" else ""
    return directory / f"{name}{suffix}"


def resolve_command(command, *, os_name=None, executable=None):
    args = shlex.split(command)
    current_os = os.name if os_name is None else os_name
    if current_os == "nt" and args and args[0] == "python3":
        args[0] = sys.executable if executable is None else executable
    return args


def stage_dist(source, destination):
    # Copy instead of symlinking so Windows works without Developer Mode or admin rights.
    shutil.copytree(source, destination)


def example(sdk, syntax):
    text = (SDK / sdk / "README.md").read_text(encoding="utf-8")
    first = text.split(f"```{syntax}\n", 1)[1].split("\n```", 1)[0]
    assert '"/v1/models"' in first and '"GET"' in first
    return first


def check_installation():
    env = dict(os.environ, PYTHONPATH=str(SDK / "python"), GOPROXY="off")
    env.pop("SANDBASE_API_KEY", None)
    for sdk in ("python", "typescript", "go"):
        readme = (SDK / sdk / "README.md").read_text(encoding="utf-8")
        section = readme.split("## Check your installation", 1)[1]
        command = section.split("```bash\n", 1)[1].split("\n```", 1)[0]
        expected = "github.com/sandbaseai/sandbase/sdk/go" if sdk == "go" else "SandBase"
        output = subprocess.check_output(resolve_command(command), cwd=SDK / sdk, env=env, text=True, encoding="utf-8", timeout=30)
        assert output.strip() == expected, output
        print(sdk, "installation OK")


def check_catalog_examples(server, work, env):
    for model in ("exa/search", "alibaba/text-embedding-v4", "openai/text-embedding-3-large"):
        text = (SDK.parent / "docs/models" / (model + ".md")).read_text(encoding="utf-8")

        def snippet(lang):
            return text.split(f"```{lang}\n", 1)[1].split("\n```", 1)[0]

        (work / "example.go").write_text(snippet("go"), encoding="utf-8")
        (work / "example.mjs").write_text(snippet("js"), encoding="utf-8")
        example_bin = binary_path(work, "example")
        subprocess.run(["go", "build", "-o", str(example_bin), str(work / "example.go")],
                       cwd=SDK / "go", env=env, check=True)
        for command in ([sys.executable, "-c", snippet("python")], ["node", "example.mjs"], [str(example_bin)]):
            server.requests = []
            result = subprocess.run(command, cwd=work, env=env, text=True, encoding="utf-8", capture_output=True,
                                    check=True, timeout=15)
            if model == "exa/search":
                # Compare all SDKs with the request shown in the same page's curl example.
                curl = shlex.split(snippet("bash"))
                payload = json.loads(curl[curl.index("-d") + 1])
                assert payload["model"] == model and payload["query"]
                assert server.requests == [("POST", "/v1/run", "Bearer " + KEY, payload)], command[0]
                output = json.loads(result.stdout)["output"] if command[0] == str(example_bin) else result.stdout.strip()
                assert output == "local-search-result", command[0]
            else:
                assert server.requests == [("POST", "/v1/embeddings", "Bearer " + KEY,
                                            {"model": model, "input": "hello"})], command[0]
                output = json.loads(result.stdout)
                if isinstance(output, dict):
                    output = output["data"][0]["embedding"]
                assert output == [0.125, 0.75], command[0]
            print(command[0], model, "OK")


def check():
    with tempfile.TemporaryDirectory() as directory, ThreadingHTTPServer(("127.0.0.1", 0), Models) as server:
        work = Path(directory)
        (work / "main.go").write_text(example("go", "go"), encoding="utf-8")
        (work / "check.mjs").write_text(example("typescript", "js"), encoding="utf-8")
        stage_dist(SDK / "typescript/dist", work / "dist")
        env = dict(os.environ, SANDBASE_API_KEY=KEY, PYTHONPATH=str(SDK / "python"),
                   SANDBASE_BASE_URL=f"http://127.0.0.1:{server.server_port}", NO_PROXY="127.0.0.1",
                   no_proxy="127.0.0.1")
        check_bin = binary_path(work, "check")
        subprocess.run(["go", "build", "-o", str(check_bin), str(work / "main.go")],
                       cwd=SDK / "go", env=env, check=True)
        commands = [[sys.executable, "-c", example("python", "python")], ["node", "check.mjs"], [str(check_bin)]]
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            for command in commands:
                server.requests = []
                for key in ("", "Bearer " + KEY):
                    result = subprocess.run(command, cwd=work, env=dict(env, SANDBASE_API_KEY=key),
                                            text=True, encoding="utf-8", capture_output=True, timeout=15)
                    output = result.stdout + result.stderr
                    assert result.returncode and not server.requests and KEY not in output, command[0]
                    assert "https://sandbaseai.github.io/cli/api-key/#format" in output, command[0]
                    if not key:
                        assert "CLI sign-in" in output and "SANDBASE_API_KEY" in output
                for status in (200, 401):
                    server.status = status
                    server.requests = []
                    result = subprocess.run(command, cwd=work, env=env, text=True, encoding="utf-8", capture_output=True, timeout=15)
                    assert server.requests == [("GET", "/v1/models", "Bearer " + KEY)], command[0]
                    output = result.stdout + result.stderr
                    assert KEY not in output and "fixture-private-detail" not in output
                    if status == 200:
                        assert result.returncode == 0 and result.stdout.strip() == "2 available models", output
                    else:
                        assert result.returncode != 0 and "401" in result.stderr
                        assert "https://sandbaseai.github.io/cli/api-key/#http-401" in result.stderr, output
                    print(command[0], status, "OK")
            check_catalog_examples(server, work, env)
        finally:
            server.shutdown()


if __name__ == "__main__":
    check_installation()
    check()
