"""Check a specific free chat ID once. No network access without --send."""
import argparse
from datetime import datetime, timezone
from email.utils import format_datetime, parsedate_to_datetime
import http.client
import json
import os
import re
import sys

HOST = "api.sandbase.ai"
MODELS = ("deepseek/deepseek-v4.1-flash:free", "deepseek/deepseek-v4.1-flash-1214:free")


def next_step(report):
    """Use fixed advice only. Never copy an upstream error or credentials."""
    result = report["result"]
    if result == "verified":
        return None
    if result == "network_error":
        return "Check connectivity and request history before retrying. A timeout does not confirm failure."
    if result == "invalid_response":
        return "The response could not be read. Keep the UTC time and request ID if available."
    if result == "unexpected_answer":
        if report["stream"]:
            return "Expected 42 and a final [DONE] marker. Check for an interrupted stream."
        return "Expected 42. Check for an incomplete reply or an error inside the response."
    return {
        401: "Check that the API key is active and belongs to the intended workspace. Keep it private.",
        402: "Verify the exact :free ID and workspace eligibility. No top-up is needed to report this issue. Share only utc and request_id (if present).",
        429: "Wait for the rate limit to reset. Do not immediately repeat the request.",
        503: "Service unavailable. Try later with the same :free ID. This does not establish balance eligibility.",
    }.get(report["status"], "Check the HTTP status and share only UTC time and request ID with support.")


def retry_hint(value):
    """Keep only a bounded delay or a normalized UTC date, never raw headers."""
    if re.fullmatch(r"[0-9]{1,9}", value):
        return {"retry_after_seconds": int(value)}
    if re.fullmatch(r"[A-Za-z]{3}, [0-9]{2} [A-Za-z]{3} [0-9]{4} [0-9]{2}:[0-9]{2}:[0-9]{2} GMT", value):
        try:
            date = parsedate_to_datetime(value)
            if format_datetime(date, usegmt=True) == value:
                return {"retry_at_utc": date.isoformat()}
        except (ValueError, OverflowError):
            pass
    return {}


def primary_choice(choices):
    """The probe asks for one answer. Never join alternatives or accept a cut-off reply."""
    if not isinstance(choices, list) or len(choices) != 1:
        return None
    choice = choices[0]
    if choice.get("index", 0) != 0 or choice.get("finish_reason") not in (None, "stop"):
        return None
    return choice


def answer(response, stream):
    if not stream:
        body = json.load(response)
        if "error" in body:
            return False
        choice = primary_choice(body["choices"])
        return choice is not None and choice["message"]["content"].strip() == "42"
    chunks = []
    for line in response:
        if not line.startswith(b"data:"):
            continue
        data = line[5:].strip()
        if data == b"[DONE]":
            return "".join(chunks).strip() == "42"
        event = json.loads(data)
        if "error" in event:
            return False
        choices = event.get("choices", [])
        if choices == []:  # A final usage event may have no choices.
            continue
        choice = primary_choice(choices)
        if choice is None:
            return False
        chunks.append(choice.get("delta", {}).get("content") or "")
    return False


def request_body(model, stream):
    if model not in MODELS:
        raise ValueError("Unsupported model")
    return {"model": model, "max_tokens": 128, "stream": stream,
            "messages": [{"role": "user", "content": "Reply with only the result of 17 + 25."}]}


def check(model, stream, key):
    payload = request_body(model, stream)
    report = {"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "model": model, "stream": stream, "status": None, "result": "network_error"}
    connection = http.client.HTTPSConnection(HOST, timeout=45)
    try:
        connection.request("POST", "/v1/chat/completions", json.dumps(payload),
                           {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
        response = connection.getresponse()
        report["status"] = response.status
        request_id = response.getheader("X-Request-ID") or ""
        if re.fullmatch(r"[a-fA-F0-9-]{16,64}", request_id) and request_id != key:
            report["request_id"] = request_id
        if response.status in (429, 503):
            retry = response.getheader("Retry-After") or ""
            if retry != key:
                report.update(retry_hint(retry.strip()))
        if response.status == 200:
            report["result"] = "verified" if answer(response, stream) else "unexpected_answer"
        else:
            report["result"] = "http_error"
    except (OSError, http.client.HTTPException):
        report["result"] = "network_error"
    except (ValueError, AttributeError, TypeError, IndexError, KeyError, RecursionError):
        report["result"] = "invalid_response"
    finally:
        connection.close()
    advice = next_step(report)
    if advice:
        report["next_step"] = advice
    return report


def support_report(path):
    """Extract trace fields from a saved diagnostic without forwarding raw input."""
    if path == "-":
        if sys.stdin.isatty():
            print("Paste SDK trace fields or free-model diagnostic JSON, then press Enter. "
                  "Do not paste keys or headers. A blank line cancels incomplete input.",
                  file=sys.stderr, flush=True)
            data = bytearray()
            depth = 0
            while len(data) <= 65536:
                line = sys.stdin.buffer.readline(65537 - len(data))
                if not line.strip():
                    break
                data.extend(line)
                # JSON strings cannot span lines. Ignore quoted braces and escaped quotes
                # when locating the outer object, then let json.loads validate the full input.
                if not depth and not line.lstrip().startswith(b"{"):
                    break
                structure = re.sub(rb'"(?:[^"\\]|\\.)*"', b"", line)
                depth += structure.count(b"{") - structure.count(b"}")
                if depth <= 0:
                    break
        else:
            data = sys.stdin.buffer.read(65537)
    else:
        with open(path, "rb") as source:
            data = source.read(65537)
    if len(data) > 65536:
        raise ValueError
    report = json.loads(data)
    if not isinstance(report, dict):
        raise ValueError
    error = report.get("error")
    if isinstance(error, dict) and ("free_model_trace" in error or "upstream_trace" in error):
        if "model" in report or "utc" in report or ("free_model_trace" in error and "upstream_trace" in error):
            raise ValueError
        if "upstream_trace" in error:
            if error.get("code") != "UPSTREAM":
                raise ValueError
            report = error["upstream_trace"]
        else:
            if error.get("code") not in ("INSUFFICIENT_BALANCE", "TOOL_ERROR"):
                raise ValueError
            report = error["free_model_trace"]
        if not isinstance(report, dict):
            raise ValueError
    elif "model" not in report:
        # Accept only the two diagnostic fields, never an entire SDK exception.
        for timestamp, identifier in (("request_utc", "request_id"), ("requestUtc", "requestId"),
                                      ("RequestUTC", "RequestID")):
            if timestamp in report and set(report) <= {timestamp, identifier}:
                stamp = report[timestamp]
                if not isinstance(stamp, str) or not stamp.endswith("Z"):
                    raise ValueError
                report = {"utc": stamp[:-1] + "+00:00", "request_id": report.get(identifier)}
                break
        else:
            raise ValueError
    elif report.get("model") not in MODELS:
        raise ValueError
    utc = report.get("utc")
    if not isinstance(utc, str) or not utc.endswith("+00:00"):
        raise ValueError
    stamp = datetime.fromisoformat(utc)
    if stamp.isoformat(timespec="seconds") != utc:
        raise ValueError
    trace = {"utc": utc}
    request_id = report.get("request_id")
    if (isinstance(request_id, str) and re.fullmatch(r"[a-fA-F0-9-]{16,64}", request_id)
            and request_id != os.getenv("SANDBASE_API_KEY", "").strip()):
        trace["request_id"] = request_id
    return trace


class DiagnosticParser(argparse.ArgumentParser):
    def error(self, message):
        # argparse may include pasted credentials in unknown arguments or invalid choices.
        self.fail("Invalid arguments. See --help for supported options and model IDs. "
                  "Only the full --send flag sends a request. Keep keys out of arguments. No request sent.")

    def fail(self, advice):
        super().error(advice)


def main():
    parser = DiagnosticParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--model", choices=MODELS, default=MODELS[0])
    parser.add_argument("--stream", action="store_true")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--check-key", action="store_true", help="check local key format without sending a request")
    action.add_argument("--send", action="store_true", help="send one live request with SANDBASE_API_KEY")
    action.add_argument("--support-report", metavar="FILE", help="extract UTC and optional request ID offline from SDK fields, Python or CLI diagnostic JSON (file or - for stdin)")
    args = parser.parse_args()
    if args.support_report is not None:
        try:
            trace = support_report(args.support_report)
        except (OSError, ValueError, RecursionError):
            parser.fail("Use SDK request time and ID fields, check_free_chat.py JSON or a CLI error with free_model_trace or upstream_trace. To paste it, use --support-report -. No request sent.")
        print(json.dumps(trace))
        return 0
    if not args.send and not args.check_key:
        print("Preview only. No request sent. Check pricing and workspace eligibility before using --send.")
        print(json.dumps(request_body(args.model, args.stream), indent=2))
        return 0
    key = os.getenv("SANDBASE_API_KEY", "").strip()
    if not re.fullmatch(r"[!-~]+", key) or key.startswith(("'", '"')) or key.endswith(("'", '"')):
        parser.fail("Set SANDBASE_API_KEY to the raw key without quotes, spaces or a Bearer prefix. "
                     "No request sent. https://sandbaseai.github.io/cli/api-key/#format")
    if args.check_key:
        print("Local key format OK. No request sent. Authentication and workspace eligibility are unverified.")
        return 0
    report = check(args.model, args.stream, key)
    print(json.dumps(report))
    return 0 if report["result"] == "verified" else 1


if __name__ == "__main__":
    sys.exit(main())
