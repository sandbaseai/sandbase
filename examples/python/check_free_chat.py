"""Check a specific free chat ID once. No network access without --send."""
import argparse
from datetime import datetime, timezone
import http.client
import json
import os
import re
import sys

HOST = "api.sandbase.ai"
MODELS = ("deepseek/deepseek-v4.1-flash:free", "deepseek/deepseek-v4.1-flash-1214:free")


def answer(response, stream):
    if not stream:
        body = json.load(response)
        if "error" in body:
            return False
        return body["choices"][0]["message"]["content"].strip() == "42"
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
        for choice in event.get("choices", []):
            chunks.append(choice.get("delta", {}).get("content") or "")
    return False


def check(model, stream, key):
    if model not in MODELS:
        raise ValueError("Unsupported model")
    payload = {"model": model, "max_tokens": 128, "stream": stream,
               "messages": [{"role": "user", "content": "Reply with only the result of 17 + 25."}]}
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
        if response.status == 200:
            report["result"] = "verified" if answer(response, stream) else "unexpected_answer"
        else:
            report["result"] = "http_error"
    except (OSError, http.client.HTTPException):
        report["result"] = "network_error"
    except (ValueError, AttributeError, TypeError, IndexError, KeyError):
        report["result"] = "invalid_response"
    finally:
        connection.close()
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=MODELS, default=MODELS[0])
    parser.add_argument("--stream", action="store_true")
    parser.add_argument("--send", action="store_true", help="send one live request with SANDBASE_API_KEY")
    args = parser.parse_args()
    if not args.send:
        print(f"Preview only: {args.model}, stream={args.stream}. Check current pricing before using --send.")
        return 0
    key = os.getenv("SANDBASE_API_KEY", "").strip()
    if not key or not key.isascii() or not key.isprintable():
        parser.error("Set SANDBASE_API_KEY locally. Do not paste it into an issue.")
    report = check(args.model, args.stream, key)
    print(json.dumps(report))
    return 0 if report["result"] == "verified" else 1


if __name__ == "__main__":
    sys.exit(main())
