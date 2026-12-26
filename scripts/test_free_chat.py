"""Offline checks for the single-request chat diagnostic."""
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/python"))
import check_free_chat as chat


class FreeChatTests(unittest.TestCase):
    def test_preview_and_unlisted_model(self):
        command = [sys.executable, str(ROOT / "examples/python/check_free_chat.py")]
        preview = subprocess.run(command, capture_output=True, text=True, check=True)
        self.assertIn("Preview only", preview.stdout)
        self.assertEqual(subprocess.run(command + ["--model", "other", "--send"], capture_output=True).returncode, 2)

    def probe(self, status, body, stream=False, request_id="102f487c-e4a3-49d1-8087-eeb508c1cc59"):
        response = io.BytesIO(body)
        response.status = status
        response.getheader = lambda name: request_id
        with patch.object(chat.http.client, "HTTPSConnection") as factory:
            conn = factory.return_value
            conn.getresponse.return_value = response
            report = chat.check(chat.MODELS[0], stream, "private-test-value")
            conn.request.assert_called_once()
            self.assertEqual(json.loads(conn.request.call_args.args[2])["model"], chat.MODELS[0])
            conn.close.assert_called_once()
            self.assertNotIn("private-test-value", json.dumps(report))
            return report

    def test_status_and_redaction(self):
        for status in (401, 402, 429, 503):
            report = self.probe(status, b"private-test-value")
            self.assertEqual(report["status"], status)
            self.assertIn("request_id", report)
            self.assertEqual(report["result"], "http_error")
        self.assertNotIn("request_id", self.probe(402, b"", request_id="private-test-value"))

    def test_success_requires_expected_content(self):
        self.assertEqual(self.probe(200, b'{"choices":[{"message":{"content":"42"}}]}')["result"], "verified")
        for body in (b"private-test-value", b'{"error":"private-test-value"}', b'{"choices":[]}'):
            self.assertNotEqual(self.probe(200, body)["result"], "verified")

    def test_stream_requires_complete_answer(self):
        events = b'data: {"choices":[{"delta":{"content":"4"}}]}\n\ndata: {"choices":[{"delta":{"content":"2"}}]}\n\n'
        self.assertNotEqual(self.probe(200, events, True)["result"], "verified")
        self.assertEqual(self.probe(200, events + b"data: [DONE]\n", True)["result"], "verified")
        self.assertNotEqual(self.probe(200, events + b'data: {"error":{}}\n\ndata: [DONE]\n', True)["result"], "verified")
