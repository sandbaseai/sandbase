"""Exercise the actual shell example against a loopback server only."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import shutil
import subprocess
import threading
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "examples/curl/run.sh"


@unittest.skipUnless(all(shutil.which(x) for x in ("bash", "curl", "jq")), "requires bash, curl and jq")
class CurlExampleTests(unittest.TestCase):
    def setUp(self):
        self.requests = []
        self.reply = (200, {"id": "test-1", "status": "completed"})
        case = self

        class Handler(BaseHTTPRequestHandler):
            def respond(self):
                data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
                case.requests.append((self.command, self.path, data))
                code, body = case.reply
                if self.headers.get("Authorization") != "Bearer example-only":
                    code = 401
                self.send_response(code)
                self.end_headers()
                self.wfile.write(json.dumps(body).encode())

            do_GET = do_POST = respond

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, args=(0.02,), daemon=True).start()
        self.addCleanup(server.shutdown)
        self.env = dict(os.environ, SANDBASE_API_KEY="example-only", NO_PROXY="127.0.0.1",
                        no_proxy="127.0.0.1", SANDBASE_WAIT_SECONDS="1",
                        SANDBASE_BASE_URL=f"http://127.0.0.1:{server.server_port}/")

    def invoke(self, *args):
        return subprocess.run(["bash", str(SCRIPT), *args], env=self.env, text=True,
                              capture_output=True, timeout=6, encoding="utf-8")

    def test_no_params(self):
        result = self.invoke("example")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(self.requests[0][2]), {"model": "example"})
        self.assertEqual(json.loads(result.stdout)["status"], "completed")

    def test_resume_never_reposts(self):
        self.reply = 200, {"id": "test-1", "status": "pending"}
        result = self.invoke("example", '{"query":"hello"}')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--resume test-1", result.stderr)
        self.reply = 200, {"id": "test-1", "status": "succeeded"}
        self.assertEqual(self.invoke("--resume", "test-1").returncode, 0)
        self.assertEqual([(m, p) for m, p, _ in self.requests],
                         [("POST", "/v1/run"), ("GET", "/v1/run/test-1")])

    def test_http_errors_do_not_repeat_or_echo_payload(self):
        for code in (401, 402, 429, 503):
            self.reply = code, {"error": "example-only"}
            result = self.invoke("example")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"HTTP {code}", result.stderr)
            self.assertNotIn("example-only", result.stderr + result.stdout)
        self.assertEqual(len(self.requests), 4)

    def test_invalid_id_or_params(self):
        for args in [("--resume", "../other"), ("example", "[]")]:
            self.assertNotEqual(self.invoke(*args).returncode, 0)
        self.assertFalse(self.requests)

    def test_terminal_failure_stops_polling(self):
        for status in ("timeout", "failed", "cancelled", "canceled"):
            self.reply = 200, {"id": "test-1", "status": status}
            result = self.invoke("--resume", "test-1")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["status"], status)
        self.assertEqual(len(self.requests), 4)
