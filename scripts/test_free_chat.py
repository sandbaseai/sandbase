"""Offline checks for the single-request chat diagnostic."""
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/python"))
import check_free_chat as chat


class FreeChatTests(unittest.TestCase):
    def test_only_explicit_send_can_call_the_service(self):
        with patch.dict(os.environ, {"SANDBASE_API_KEY": "mock-secret"}), patch.object(chat, "check") as check:
            for args in (["--se"], ["--sen"], ["--key", "mock-secret"], ["--model", "mock-secret"],
                         ["--send=mock-secret"], ["--send", "--check-key"]):
                with self.subTest(args=args), patch.object(sys, "argv", [chat.__file__, *args]), \
                        patch("sys.stderr", new_callable=io.StringIO) as error:
                    with self.assertRaises(SystemExit) as stopped:
                        chat.main()
                    self.assertEqual(stopped.exception.code, 2)
                    self.assertNotIn("mock-secret", error.getvalue())
                    self.assertIn("No request sent", error.getvalue())
                    check.assert_not_called()
            check.return_value = {"result": "verified"}
            with patch.object(sys, "argv", [chat.__file__, "--send"]), patch("sys.stdout", new_callable=io.StringIO):
                self.assertEqual(chat.main(), 0)
            check.assert_called_once_with(chat.MODELS[0], False, "mock-secret")

    def test_retry_timing_is_normalized_without_leaking_headers(self):
        self.assertEqual(self.probe(429, b"", retry="60")["retry_after_seconds"], 60)
        report = self.probe(503, b"", retry="Wed, 21 Oct 2015 07:28:00 GMT")
        self.assertEqual(report["retry_at_utc"], "2015-10-21T07:28:00+00:00")
        for header in ["999999999999999", "30 private-test-value", "Wed, 31 Feb 2015 07:28:00 GMT",
                       "Thu, 21 Oct 2015 07:28:00 GMT"]:
            self.assertEqual(chat.retry_hint(header), {})
        self.assertNotIn("retry_after_seconds", self.probe(402, b"", retry="60"))

    def test_offline_support_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "private.json"
            command = [sys.executable, chat.__file__, "--support-report", str(path)]
            utc = "2026-12-26T07:15:00+00:00"
            key = "a" * 32  # synthetic request-ID-shaped value
            for value in (None, "secret", key, "12345678-1234-1234-1234-123456789abc"):
                report = dict(model=chat.MODELS[0], utc=utc, request_id=value, status=402, raw="secret")
                path.write_text(json.dumps(report), encoding="utf-8")
                result = subprocess.run(command, capture_output=True, text=True,
                                        env={**os.environ, "SANDBASE_API_KEY": key}, check=True, encoding="utf-8")
                expected = {"utc": utc}
                if value and value.startswith("1234"):
                    expected["request_id"] = value
                self.assertEqual(json.loads(result.stdout), expected)
                self.assertEqual(result.stderr, "")
            for content in ("secret", "[]", json.dumps(dict(model=chat.MODELS[0], utc=utc+"secret"))):
                path.write_text(content, encoding="utf-8")
                result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(result.returncode, 2)
                self.assertNotIn("secret", result.stdout + result.stderr)
            self.assertEqual(subprocess.run(command + ["--send"], capture_output=True).returncode, 2)

    def test_pasted_support_report(self):
        command = [sys.executable, chat.__file__, "--support-report", "-"]
        stamp = "2026-12-26T07:15:00+00:00"
        trace = dict(utc=stamp, request_id="a123456789abcdef")
        for model in chat.MODELS:
            report = json.dumps(dict(trace, model=model, status=402, extra="private"))
            result = subprocess.run(command, input=report + "\r\n", capture_output=True, text=True, check=True,
                                    env={**os.environ, "SANDBASE_API_KEY": ""}, encoding="utf-8")
            self.assertEqual(json.loads(result.stdout), trace)
            self.assertEqual(result.stderr, "")
        for data in ("", "private", report + "\n" + report, report + " " * 65536):
            result = subprocess.run(command, input=data, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("private", result.stderr)
        result = subprocess.run(command + ["--send"], input=report, text=True, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 2)

    def test_sdk_support_fields(self):
        command = [sys.executable, chat.__file__, "--support-report", "-"]
        for timestamp, identifier in (("request_utc", "request_id"), ("requestUtc", "requestId"),
                                      ("RequestUTC", "RequestID")):
            fields = {timestamp: "2026-12-29T14:55:23Z", identifier: "123456789abcdef0"}
            result = subprocess.run(command, input=json.dumps(fields), capture_output=True, text=True, check=True, encoding="utf-8")
            self.assertEqual(json.loads(result.stdout), {"utc": "2026-12-29T14:55:23+00:00",
                                                         "request_id": fields[identifier]})
            for bad in ({**fields, "body": "private"}, {timestamp: "2026-02-30T14:55:23Z"}):
                result = subprocess.run(command, input=json.dumps(bad), capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(result.returncode, 2)
                self.assertNotIn("private", result.stderr + result.stdout)

    def test_cli_support_report(self):
        trace = dict(utc="2026-12-29T14:55:23+00:00", request_id="123456789abcdef0")
        error = dict(code="INSUFFICIENT_BALANCE", free_model_trace=dict(trace, raw="private"), hint="private")
        command = [sys.executable, chat.__file__, "--support-report", "-"]
        data = json.dumps(dict(error=error), indent=2)
        result = subprocess.run(command, input=data, capture_output=True, text=True, check=True, encoding="utf-8")
        self.assertEqual(json.loads(result.stdout), trace)
        self.assertEqual(result.stderr, "")
        terminal = io.TextIOWrapper(io.BytesIO((data + "\n").encode()))
        with patch.object(sys, "stdin", terminal), patch.object(terminal, "isatty", return_value=True), patch.object(sys, "stderr", io.StringIO()):
            self.assertEqual(chat.support_report("-"), trace)
        upstream = dict(code="UPSTREAM", upstream_trace=trace, message="private")
        data = json.dumps(dict(error=upstream, run_id="private"))
        result = subprocess.run(command, input=data, capture_output=True, text=True, check=True, encoding="utf-8")
        self.assertEqual(json.loads(result.stdout), trace)
        self.assertEqual(result.stderr, "")
        for bad in [dict(error=dict(upstream, code="AUTH_FAILED")), dict(error=dict(error, upstream_trace=trace)),
                    dict(error=dict(upstream, upstream_trace=None)), dict(error=error, model=chat.MODELS[0]), dict(error=dict(error, code="AUTH_FAILED")),
                    dict(error=dict(error, free_model_trace=None)), dict(error=error, raw="x" * 65536)]:
            result = subprocess.run(command, input=json.dumps(bad), capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("private", result.stderr)

    def test_terminal_paste_stops_after_one_complete_object(self):
        trace = dict(utc="2026-12-29T14:55:23+00:00", request_id="123456789abcdef0")
        error = dict(code="TOOL_ERROR", message='private } } " }', free_model_trace=trace)
        pretty = json.dumps(dict(error=error), indent=2)
        for data in ("\n".join("    " + line for line in pretty.splitlines()),
                     "\n".join(line.strip() for line in pretty.splitlines()),
                     '{"requestUtc":\n"2026-12-29T14:55:23Z",\n"requestId":"123456789abcdef0"}'):
            terminal = io.TextIOWrapper(io.BytesIO((data + "\r\nnext line\n").encode()))
            prompt = io.StringIO()
            with patch.object(sys, "stdin", terminal), patch.object(terminal, "isatty", return_value=True), patch.object(sys, "stderr", prompt):
                self.assertEqual(chat.support_report("-"), trace)
                self.assertEqual(terminal.buffer.readline(), b"next line\n")
                self.assertNotIn("private", prompt.getvalue())

    def test_terminal_paste_rejects_incomplete_and_oversized_objects(self):
        for data in (b"{\n\n", b"{\n" + b"x" * 65535):
            terminal = io.TextIOWrapper(io.BytesIO(data))
            with patch.object(sys, "stdin", terminal), patch.object(terminal, "isatty", return_value=True), patch.object(sys, "stderr", io.StringIO()):
                with self.assertRaises(ValueError):
                    chat.support_report("-")

    def test_preview_and_unlisted_model(self):
        command = [sys.executable, str(ROOT / "examples/python/check_free_chat.py")]
        for model in chat.MODELS:
            for stream in (False, True):
                args = command + ["--model", model] + (["--stream"] if stream else [])
                preview = subprocess.run(args, capture_output=True, text=True, check=True,
                                         env=dict(os.environ, SANDBASE_API_KEY="mock-secret"), encoding="utf-8")
                notice, body = preview.stdout.split("\n", 1)
                self.assertIn("Preview only", notice)
                self.assertNotIn("mock-secret", preview.stdout + preview.stderr)
                self.assertEqual(json.loads(body), chat.request_body(model, stream))
        self.assertEqual(subprocess.run(command + ["--model", "other", "--send"], capture_output=True).returncode, 2)

    def test_key_preflight_never_sends_or_prints_credentials(self):
        for key in ("", "Bearer mock-secret", "mock-secret other", "mock-secret\nother",
                    '"mock-secret"', "'mock-secret'", "mock-secret\u200b"):
            for action in ("--send", "--check-key"):
                with self.subTest(action=action), patch.dict(chat.os.environ, SANDBASE_API_KEY=key), \
                        patch.object(sys, "argv", ["check", action]), patch.object(chat, "check") as request, \
                        patch("sys.stderr", new_callable=io.StringIO) as output:
                    with self.assertRaises(SystemExit) as error:
                        chat.main()
                    self.assertEqual(error.exception.code, 2)
                    self.assertIn("No request sent", output.getvalue())
                    self.assertNotIn("mock-secret", output.getvalue())
                    request.assert_not_called()
        with patch.dict(chat.os.environ, SANDBASE_API_KEY=" mock-secret "), \
                patch.object(sys, "argv", ["check", "--check-key"]), patch.object(chat, "check") as request, \
                patch("sys.stdout", new_callable=io.StringIO) as output:
            self.assertEqual(chat.main(), 0)
            self.assertIn("No request sent", output.getvalue())
            self.assertNotIn("mock-secret", output.getvalue())
            request.assert_not_called()

    def probe(self, status, body, stream=False, request_id="102f487c-e4a3-49d1-8087-eeb508c1cc59", retry=None):
        response = io.BytesIO(body)
        response.status = status
        response.getheader = lambda name: retry if name == "Retry-After" else request_id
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
        for status, hint in [(401, "API key"), (402, ":free"), (429, "rate limit"),
                             (503, "Service unavailable"), (500, "HTTP status")]:
            report = self.probe(status, b"private-test-value")
            self.assertEqual(report["status"], status)
            self.assertIn("request_id", report)
            self.assertEqual(report["result"], "http_error")
            self.assertIn(hint, report["next_step"])
        self.assertNotIn("request_id", self.probe(402, b"", request_id="private-test-value"))

    def test_guidance_does_not_leak_network_errors(self):
        with patch.object(chat.http.client, "HTTPSConnection") as factory:
            conn = factory.return_value
            conn.request.side_effect = TimeoutError("private-test-value")
            report = chat.check(chat.MODELS[0], False, "private-test-value")
            self.assertEqual(report["result"], "network_error")
            self.assertIn("connectivity", report["next_step"])
            self.assertNotIn("private-test-value", json.dumps(report))
            conn.request.assert_called_once()
            conn.close.assert_called_once()

    def test_success_requires_expected_content(self):
        self.assertEqual(self.probe(200, b'{"choices":[{"message":{"content":"42"}}]}')["result"], "verified")
        for body in (b"private-test-value", b'{"error":"private-test-value"}', b'{"choices":[]}'):
            self.assertNotEqual(self.probe(200, body)["result"], "verified")

    def test_different_choices_cannot_combine_into_one_answer(self):
        first = {"index": 0, "delta": {"content": "4"}}
        other = {"index": 1, "delta": {"content": "2"}}
        for groups in ([[first, other]], [[first], [other]]):
            stream = "".join("data: " + json.dumps({"choices": group}) + "\n\n" for group in groups)
            report = self.probe(200, (stream + "data: [DONE]\n").encode(), True)
            self.assertEqual(report["result"], "unexpected_answer")

    def test_explicit_finish_reason_and_usage_events(self):
        for reason in ("stop", "length", "content_filter"):
            choice = {"index": 0, "message": {"content": "42"}, "finish_reason": reason}
            body = json.dumps({"choices": [choice]}).encode()
            stream = ('data: {"choices":[{"index":0,"delta":{"content":"42"}}]}\n\n'
                      'data: {"choices":[{"index":0,"delta":{},"finish_reason":"' + reason + '"}]}\n\n'
                      'data: {"choices":[],"usage":{}}\n\ndata: [DONE]\n').encode()
            for payload, streaming in [(body, False), (stream, True)]:
                report = self.probe(200, payload, streaming)
                self.assertEqual(report["result"] == "verified", reason == "stop")

    def test_deeply_nested_response_returns_a_diagnostic(self):
        self.assertEqual(self.probe(200, b"[" * 2000 + b"]" * 2000)["result"], "invalid_response")

    def test_stream_requires_complete_answer(self):
        events = b'data: {"choices":[{"delta":{"content":"4"}}]}\n\ndata: {"choices":[{"delta":{"content":"2"}}]}\n\n'
        self.assertIn("[DONE]", self.probe(200, events, True)["next_step"])
        self.assertEqual(self.probe(200, events + b"data: [DONE]\n", True)["result"], "verified")
        self.assertNotEqual(self.probe(200, events + b'data: {"error":{}}\n\ndata: [DONE]\n', True)["result"], "verified")
