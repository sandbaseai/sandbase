"""Offline client regressions; no credentials or live API calls required."""
import io
import time
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

# CI uses python -I after installation. Keep the checkout off that import path.
if not sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sandbase import SandBase, SandBaseError, _last_assistant_text


class Response(io.BytesIO):
    def __init__(self, value):
        super().__init__(json.dumps(value).encode() if value is not None else b"")


class ClientTests(unittest.TestCase):
    def test_agent_session_recovery(self):
        for failure in (OSError("network"), SandBaseError("busy", 503, request_id="trace")):
            with patch.object(self.client, "request", side_effect=[{"id": "ses_test"}, failure]) as request:
                with self.assertRaises(SandBaseError) as caught:
                    self.client.run_agent("agt_test", "hello")
                error = caught.exception
                self.assertEqual(error.session_id, "ses_test")
                self.assertIsNone(error.run_id)
                self.assertIs(error if isinstance(failure, SandBaseError) else error.__cause__, failure)
                self.assertEqual([call.args[0] for call in request.call_args_list], ["POST", "GET"])

    def test_session_id_only_after_submission(self):
        with patch.object(self.client, "request", side_effect=SandBaseError("rejected", 400)):
            with self.assertRaises(SandBaseError) as caught:
                self.client.run_agent("agt_test", "hello")
            self.assertIsNone(caught.exception.session_id)
        with patch.object(self.client, "request", side_effect=[{}, {}, {}, {"status": "running"}]) as request:
            with self.assertRaises(SandBaseError) as caught:
                self.client.send("ses_test", "next", timeout=0)
            self.assertEqual(caught.exception.session_id, "ses_test")
            self.assertEqual([call.args[0] for call in request.call_args_list], ["GET", "POST", "GET", "GET"])

    def test_paged_output_stops_at_user(self):
        def message(text):
            return {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": text}]}

        first = {"data": [message("end")] + [{"type": "tool_call"}] * 49, "has_more": True, "last_id": "x+y"}
        second = {"data": [message("start"), {"type": "message", "role": "user"}, message("old")], "has_more": True}
        client = SandBase("demo")
        with patch.object(client, "request", side_effect=[first, second]) as request:
            self.assertEqual(client._latest_output("ses_test"), "start\nend")
            self.assertTrue(request.call_args.args[1].endswith("&after=x%2By"))
        with patch.object(client, "request", side_effect=[first, first]):
            with self.assertRaisesRegex(SandBaseError, "pagination"):
                client._latest_output("ses_test")

    def test_send_with_full_turn_page(self):
        client = SandBase("demo")
        def page(latest):
            return {"data": [{"id": str(i), "status": "completed"} for i in range(latest, latest - 20, -1)]}

        with patch.object(client, "request", side_effect=[page(20), {}, page(21), {"data": []}]) as request:
            result = client.send("ses_test", "next")
        self.assertEqual(result["turn"]["id"], "21")
        self.assertEqual([call.args[0] for call in request.call_args_list], ["GET", "POST", "GET", "GET"])

    def test_official_version_prefix(self):
        with patch.dict("os.environ", {"SANDBASE_BASE_URL": "https://api.sandbase.ai/v1/"}):
            with patch("urllib.request.urlopen", return_value=Response({})) as http:
                SandBase("demo").submit("demo/test")
                self.assertEqual(http.call_args.args[0].full_url, "https://api.sandbase.ai/v1/run")
        self.assertEqual(SandBase("demo", base_url="https://proxy.example/v1/").base_url,
                         "https://proxy.example/v1")

    @patch.dict("os.environ", {"SANDBASE_API_KEY": " demo-key\r\n"})
    def test_pasted_key(self):
        self.assertEqual(SandBase().api_key, "demo-key")
        for value in ("  ", "demo\nkey", "Bearer demo", "demo\x00key", "demo\u200bkey"):
            with self.assertRaises(SandBaseError) as error:
                SandBase(value)
            self.assertNotIn("demo", str(error.exception))

    def setUp(self):
        self.client = SandBase(api_key="test-key", base_url="https://example.test/")

    def test_missing_key(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaisesRegex(SandBaseError, "missing API key"):
                SandBase()

    def test_environment_configuration(self):
        with patch.dict("os.environ", {"SANDBASE_API_KEY": "test-key", "SANDBASE_BASE_URL": "https://example.test/"}):
            client = SandBase()
            self.assertEqual(client.api_key, "test-key")
            self.assertEqual(client.base_url, "https://example.test")

    def test_request_serialization_auth_and_timeout(self):
        with patch("urllib.request.urlopen", return_value=Response({"id": "r1", "status": "completed"})) as http:
            self.client.submit("exa/search", query="AI agents")
        request = http.call_args.args[0]
        self.assertEqual(request.full_url, "https://example.test/v1/run")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
        self.assertTrue(request.get_header("User-agent").startswith("sandbase-python/"))
        self.assertEqual(json.loads(request.data), {"model": "exa/search", "query": "AI agents"})
        self.assertEqual(http.call_args.kwargs["timeout"], 300)

    def test_http_errors_preserve_status_and_body(self):
        for raw, expected in [(b'{"error":"invalid input"}', {"error": "invalid input"}), (b"gateway unavailable", "gateway unavailable")]:
            with self.subTest(raw=raw):
                error = HTTPError("https://example.test", 400, "bad request", {}, io.BytesIO(raw))
                with patch("urllib.request.urlopen", side_effect=error), self.assertRaises(SandBaseError) as caught:
                    self.client.get("r1")
                self.assertEqual(caught.exception.status, 400)
                self.assertEqual(caught.exception.body, expected)

    def test_http_diagnostics(self):
        client = SandBase(api_key="aaaaaaaaaaaaaaaaB", base_url="https://example.test")
        for rid, delay, valid in [("102f487c-e4a3-49d1-8087-eeb508c1cc59", "0", True),
                                  ("unexpected response", "-1", False),
                                  ("unexpected response", "Wed, 21 Oct 2015 07:28:00 GMT", False),
                                  ("unexpected response", "Fri, 31 Feb 2023 07:28:00 GMT", False),
                                  ("unexpected response", "Thu, 21 Oct 2015 07:28:00 GMT", False),
                                  ("unexpected response", "Wed, 21 Oct 2015 07:28:00 GMT private", False),
                                  ("AAAAAAAAAAAAAAAAB", "-1", False),
                                  ("1234-AAAAAAAAAAAAAAAAB", "-1", False),
                                  ("aaaaaaaaaaaaaaaB", "-1", False),
                                  ("aaaaaaaaaaaaaaaaB", "tomorrow", False)]:
            headers = {"X-Request-ID": rid, "Retry-After": delay}
            error = HTTPError(client.base_url, 503, "ignored", headers, io.BytesIO(b"private-response"))
            with patch("urllib.request.urlopen", side_effect=error) as http, self.assertRaises(SandBaseError) as caught:
                client.request("POST", "/v1/run")
            http.assert_called_once()
            failure = caught.exception
            self.assertEqual(failure.body, "private-response")
            self.assertEqual(failure.status, 503)
            time.strptime(failure.request_utc, "%Y-%m-%dT%H:%M:%SZ")
            self.assertEqual(failure.request_id, rid if valid else None)
            self.assertEqual(failure.retry_after_seconds, 0 if valid else None)
            expected = "2015-10-21T07:28:00Z" if delay == "Wed, 21 Oct 2015 07:28:00 GMT" else None
            self.assertEqual(failure.retry_at_utc, expected)
            self.assertIn("Service unavailable", str(failure))
            self.assertNotIn("private-response", str(failure))

    def test_402_without_request_id_keeps_request_start(self):
        client = SandBase(api_key="test", base_url="https://example.test")
        error = HTTPError(client.base_url, 402, "ignored", {}, io.BytesIO(b""))
        with patch("time.time", return_value=1704067200) as clock:
            def reject(*args, **kwargs):
                clock.return_value += 10
                raise error

            with patch("urllib.request.urlopen", side_effect=reject) as http, self.assertRaises(SandBaseError) as caught:
                client.request("POST", "/v1/chat/completions")
        http.assert_called_once()
        self.assertEqual(caught.exception.status, 402)
        self.assertIn("request_utc and request_id", str(caught.exception))
        self.assertIn("/free-models/#http-402", str(caught.exception))
        self.assertIsNone(caught.exception.request_id)
        self.assertEqual(caught.exception.request_utc, "2024-01-01T00:00:00Z")

    def test_empty_response(self):
        with patch("urllib.request.urlopen", return_value=Response(None)):
            self.assertIsNone(self.client.request("DELETE", "/v1/example"))

    def test_sync_run_does_not_poll(self):
        result = {"id": "r1", "status": "completed", "output": {"results": []}}
        with patch.object(self.client, "submit", return_value=result), patch.object(self.client, "get") as get:
            self.assertEqual(self.client.run("exa/search"), result)
            get.assert_not_called()

    def test_async_run_polls_without_resubmitting(self):
        done = {"id": "r1", "status": "completed", "outputs": [{"url": "https://example.test/result.png"}]}
        with patch.object(self.client, "submit", return_value={"id": "r1", "status": "pending"}) as submit, patch.object(self.client, "get", side_effect=[{"id": "r1", "status": "processing"}, done]) as get, patch("sandbase.time.sleep"):
            self.assertEqual(self.client.run("image-model"), done)
            submit.assert_called_once()
            self.assertEqual(get.call_count, 2)

    def test_failed_run_can_be_inspected(self):
        failed = {"id": "r1", "status": "failed", "error": "provider error"}
        with patch.object(self.client, "submit", return_value=failed):
            with self.assertRaises(SandBaseError) as caught:
                self.client.run("example")
            self.assertEqual(caught.exception.body, failed)
            self.assertEqual(self.client.run("example", raise_on_failure=False), failed)

    def test_server_timeout_stops_polling_and_preserves_result(self):
        result = {"id": "r1", "status": "timeout"}
        with patch.object(self.client, "submit", return_value={"id": "r1", "status": "pending"}), \
             patch.object(self.client, "get", side_effect=[result]) as get:
            with self.assertRaisesRegex(SandBaseError, "r1 timeout") as caught:
                self.client.run("example")
            self.assertEqual(caught.exception.body, result)
            get.assert_called_once_with("r1")
        with patch.object(self.client, "submit", return_value=result):
            self.assertEqual(self.client.run("example", raise_on_failure=False), result)

    def test_poll_delay_is_bounded_by_remaining_time(self):
        pending = {"id": "r1", "status": "processing"}
        for interval, delay in [(2, 0.25), (0.125, 0.125)]:
            with patch.object(self.client, "get", return_value=pending) as get, \
                    patch("sandbase.time.monotonic", side_effect=[0, 0.25, 0.51]), \
                    patch("sandbase.time.sleep") as sleep:
                with self.assertRaisesRegex(SandBaseError, "after 0[.]5s") as caught:
                    self.client.wait("r1", timeout=0.5, interval=interval)
                self.assertEqual(caught.exception.body, pending)
                get.assert_called_once_with("r1")
                sleep.assert_called_once_with(delay)

    def test_resume_after_poll_failure(self):
        for failed in (SandBaseError("HTTP 503", 503, {"private": True}, request_id="trace"), ConnectionResetError()):
            steps = [failed, {"id": "r1", "status": "completed"}]
            if isinstance(failed, ConnectionResetError):
                steps.insert(0, {"id": "r1", "status": "processing"})
            with patch.object(self.client, "submit", return_value={"id": "r1", "status": "pending"}) as submit, \
                    patch.object(self.client, "get", side_effect=steps) as get, patch("sandbase.time.sleep"):
                with self.assertRaises(SandBaseError) as caught:
                    self.client.run("demo")
                error = caught.exception
                self.assertEqual(error.run_id, "r1")
                if isinstance(failed, SandBaseError):
                    self.assertIs(error, failed)
                    self.assertEqual((error.run_status, error.request_id, error.body), ("pending", "trace", {"private": True}))
                else:
                    self.assertIs(error.__cause__, failed)
                    self.assertEqual(error.run_status, "processing")
                self.assertEqual(self.client.wait(error.run_id)["status"], "completed")
                get.assert_called_with("r1")
                submit.assert_called_once()

    def test_wait_timeout_preserves_run(self):
        pending = {"id": "r1", "status": "processing"}
        with patch.object(self.client, "get", return_value=pending), patch("sandbase.time.monotonic", side_effect=[0, 2]):
            with self.assertRaises(SandBaseError) as caught:
                self.client.wait("r1", timeout=1)
            self.assertEqual(caught.exception.body, pending)

    def test_terminal_cancelled_run_stops_polling(self):
        for status in ("cancelled", "canceled", "succeeded"):
            with patch.object(self.client, "get", return_value={"id": "r1", "status": status}) as get:
                self.assertEqual(self.client.wait("r1")["status"], status)
                get.assert_called_once()

    def test_agent_output_preserves_parts_and_discards_previous_turn(self):
        items = [
            {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "old"}]},
            {"type": "message", "role": "user", "content": []},
            {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "first"}, {"type": "output_text", "text": "second"}]},
            {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "third"}]},
        ]
        self.assertEqual(_last_assistant_text(items), "first\nsecond\nthird")
        with patch.object(self.client, "request", return_value={"data": list(reversed(items))}):
            self.assertEqual(self.client._latest_output("s1"), "first\nsecond\nthird")


if __name__ == "__main__":
    unittest.main()
