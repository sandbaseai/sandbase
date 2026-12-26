#!/usr/bin/env bash
# Run a capability once, or resume polling an existing run without resubmitting it.
#   ./run.sh exa/search '{"query":"AI agents","numResults":3}'
#   ./run.sh --resume RUN_ID
set -euo pipefail
usage() { echo "Usage: $0 MODEL '[JSON object]' | $0 --resume RUN_ID" >&2; }
if [[ ${1:-} == --help ]]; then usage; exit 0; fi
if [[ $# -lt 1 || $# -gt 2 ]]; then usage; exit 2; fi
for tool in curl jq; do
  command -v "$tool" >/dev/null || { echo "Install $tool to use this example." >&2; exit 2; }
done
: "${SANDBASE_API_KEY:?set SANDBASE_API_KEY in your shell}"
base=${SANDBASE_BASE_URL:-https://api.sandbase.ai}
base=${base%/}
timeout=${SANDBASE_WAIT_SECONDS:-900}
[[ $timeout =~ ^[1-9][0-9]{0,5}$ ]] || { echo 'SANDBASE_WAIT_SECONDS must be 1 to 999999.' >&2; exit 2; }

request() {
  local result http payload
  # Keep the key out of the curl command line. Never automatically replay a POST.
  if ! result=$(printf 'Authorization: Bearer %s\n' "$SANDBASE_API_KEY" |
    curl -sS --connect-timeout 10 --max-time 120 -H @- -w $'\n%{http_code}' "$@"); then
    echo "Network error. Check run history before submitting again." >&2
    return 1
  fi
  http=${result##*$'\n'}
  payload=${result%$'\n'*}
  case "$http" in
    2??) printf '%s\n' "$payload" ;;
    401) echo 'HTTP 401. Check SANDBASE_API_KEY in this shell.' >&2; return 1 ;;
    402) echo 'HTTP 402. Check the model ID, price and available balance.' >&2; return 1 ;;
    429|503) echo "HTTP $http. Wait before retrying. Check run history to avoid duplicate work." >&2; return 1 ;;
    *) echo "HTTP $http. Check the endpoint, model ID and input schema." >&2; return 1 ;;
  esac
}

valid_id() { [[ $1 =~ ^[a-zA-Z0-9_-]+$ ]]; }
if [[ $1 == --resume ]]; then
  id=${2:-}
  valid_id "$id" || { usage; exit 2; }
  run=$(request "$base/v1/run/$id")
else
  params=${2-'{}'}
  body=$(jq -cn --arg m "$1" --argjson p "$params" 'if ($p|type) == "object" then $p + {model:$m} else error("Expected a JSON object") end')
  run=$(request "$base/v1/run" -H 'Content-Type: application/json' -d "$body")
  id=$(jq -r '.id // empty' <<<"$run")
fi

deadline=$((SECONDS + timeout))
delay=2
while true; do
  status=$(jq -er '.status | strings' <<<"$run") || { echo 'Missing run status. Check run history.' >&2; exit 1; }
  case "$status" in
    completed|succeeded) jq . <<<"$run"; exit 0 ;;
    failed|timeout|cancelled|canceled|expired) jq . <<<"$run"; exit 1 ;;
    running|pending|queued|processing|in_progress) ;;
    *) echo "Unexpected run status. Check run history." >&2; exit 1 ;;
  esac
  valid_id "$id" || { echo 'Missing or invalid run ID. Check run history.' >&2; exit 1; }
  if [[ $delay == 2 ]]; then echo "Resume without resubmitting: $0 --resume $id" >&2; fi
  if (( SECONDS + delay > deadline )); then
    echo 'Polling timed out. Work may continue on the server.' >&2
    exit 1
  fi
  sleep "$delay"
  if (( delay < 15 )); then delay=$((delay * 3 / 2)); fi
  run=$(request "$base/v1/run/$id")
done
