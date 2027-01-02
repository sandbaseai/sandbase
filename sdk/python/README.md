# sandbase (Python)

Python 3.9+ with the standard library. If pip cannot download build dependencies, [run the SDK without pip](#run-without-pip).

From a new directory, download just the SDK and install it in an isolated environment on macOS or Linux. From an existing sparse checkout, run `git sparse-checkout add sdk/python` at the repository root to keep your other SDKs. With a full checkout, start at the virtual environment step.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/sandbaseai/sandbase.git
cd sandbase
git sparse-checkout add sdk/python
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install ./sdk/python
```

On Windows, run these commands in PowerShell from a new directory with Git and the Python launcher installed. If you already have `sdk/python` in your checkout, start at `py -3 -m venv .venv` from the repository root.

```powershell
git clone --depth 1 --filter=blob:none --sparse https://github.com/sandbaseai/sandbase.git
cd sandbase
git sparse-checkout add sdk/python
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install ./sdk/python
```

## API base URL

The default API origin is `https://api.sandbase.ai`. Leave `SANDBASE_BASE_URL` unset to use it. The SDK adds `/v1` to requests and also accepts the OpenAI-compatible address `https://api.sandbase.ai/v1`. For a custom proxy, supply the path before the SDK’s `/v1`. If you see `/v1/v1` in a 404 response, check the configured base path.

## Check your installation

From the repository root, check that Python can import the client. Expect `SandBase`. If the module is missing, repeat the install with the same virtual environment.

macOS or Linux with the virtual environment active:

```bash
python3 -c "from sandbase import SandBase; print(SandBase.__name__)"
```

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -c "from sandbase import SandBase; print(SandBase.__name__)"
```

This check needs no API key. Continue with authentication only after it succeeds.

## Run without pip

If installation stalls at `Installing build dependencies` or reports `No matching distribution found for setuptools`, you can use the SDK source directly. Start in your repository root or extract the [SandBase ZIP](https://github.com/sandbaseai/sandbase/archive/refs/heads/main.zip) and open a terminal in `sandbase-main`.

On macOS or Linux, run these commands without network access or an API key.

```bash
cd sdk/python
python3 -S -c "from sandbase import SandBase; print(SandBase.__name__)"
python3 -S -m unittest discover -s tests
```

On Windows, use PowerShell with the Python launcher.

```powershell
cd sdk/python
py -3 -S -c "from sandbase import SandBase; print(SandBase.__name__)"
py -3 -S -m unittest discover -s tests
```

Expect `SandBase` and a test summary ending in `OK`. The `-S` flag skips site packages. Save a Python SDK example as `example.py` in `sdk/python` and check its syntax with `python3 -m py_compile example.py` or `py -3 -m py_compile example.py`. Keep the file beside the `sandbase` package. This method leaves other projects unchanged. Live requests require network access and may use credits.

## Set your API key

In Windows PowerShell, [set and verify the key at a masked prompt](https://sandbaseai.github.io/cli/api-key/#powershell). Keep this terminal open for the examples below.

In Bash or Zsh, run this line separately. Paste your [SandBase API key](https://www.sandbase.ai/console/keys) at the hidden prompt and press Enter. Start your program from this terminal.

```bash
printf 'SandBase API key: ' >&2 && IFS= read -rs SANDBASE_API_KEY && printf '\n' >&2 && export SANDBASE_API_KEY
```

## Check your API key

This read-only check calls `GET /v1/models` without running a model or a data API. It prints the number of language models returned. HTTP 401 means authentication failed. Check the key in the same terminal before continuing.

Run `.\.venv\Scripts\python.exe` in Windows PowerShell or `python3` in the activated environment on macOS or Linux, then paste this example.

```python
from sandbase import SandBase

sb = SandBase()
models = sb.request("GET", "/v1/models")
if not isinstance(models.get("data"), list):
    raise ValueError("Expected a model list")

print(len(models["data"]), "available models")
```

## Optional live search

[Find the exact model or API ID](https://sandbaseai.github.io/cli/catalog/) and keep any `:free` suffix. Check the [Exa Search input schema](../../catalog/models/exa/search.json) and [current pricing](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#inspect) before running this example. A live search can use quota or credits. If you change the ID, check its required inputs too.

Reuse `sb` in the same Python session.

```python
# Any capability, sync or async: run() returns the finished result
r = sb.run("exa/search", query="AI agents", numResults=3)
print(r["output"] if r.get("output") is not None else r.get("outputs", r))
```

### Optional video generation

Running this block creates a separate billable video job. [Check the video price and inputs](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedance%2F2.5%2Ftext-to-video#inspect) first.

```python
job = sb.submit("bytedance/seedance/2.5/text-to-video", prompt="a cat surfing", duration=4)
video = sb.wait(job["id"], timeout=900)
print(video["outputs"][0]["url"], sb.cost(job["id"])["cost"])
```

### Optional chat request

This sends a separate prompt and can consume credits. [Check token pricing](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.1-sol#inspect) first.

```python
print(sb.chat("openai/gpt-6.1-sol", [{"role": "user", "content": "Hi"}])["choices"][0]["message"]["content"])
```

Every model's fields and price: [index](../../catalog/index.json) → `record` or [`docs/INDEX.md`](../../docs/INDEX.md).

## Agents

```python
agent = sb.create_agent("deepseek/deepseek-v4-flash", "Answer in one short sentence.")
r = sb.run_agent(agent["id"], "What is 2+2?")      # {"session_id", "status", "output", "turn"}
r2 = sb.send(r["session_id"], "And times 10?")       # follow-up in the same Session
```

After submission, `run_agent` and `send` attach `session_id` to a `SandBaseError` if waiting fails. In your exception handler, save `error.session_id` when present and read the [session status](https://www.sandbase.ai/docs/agents/sessions#status-and-failures) with `sb.request("GET", f"/v1/agents/sessions/{error.session_id}")`. A timeout does not cancel the turn. Calling `send` again submits new input.

To invoke an existing HTTP Service separately, use `sb.invoke_service(service_id, "What is 7+7?")`.

## Sandboxes

Use the official E2B SDK (`pip install e2b`) with `E2B_API_URL=https://sandbox.sandbase.ai`, `E2B_DOMAIN=sandbox.sandbase.ai` and your SandBase key as `E2B_API_KEY`. See [`examples/sandbox/python`](../../examples/sandbox/python/hello_sandbox.py).

## Setup and configuration

See [Quick Start](https://www.sandbase.ai/docs/getting-started/quickstart) for website, API and AI-tool setup. Calls may use your balance; inspect current schemas and prices before running examples. Keep your key on the server.

The constructor `timeout` is the timeout for each HTTP request in seconds. `wait(..., timeout=900)` separately bounds polling between requests, not an in-flight request. A timeout does not cancel server-side work: check run history and resume the existing run rather than submitting it again.

From the repository root, test the source without pip or an API key:

```sh
python3 -S -m unittest discover -s sdk/python/tests -v
```

In PowerShell use `py -3` in place of `python3`. To check a package installed in your virtual environment, run `python -I -m unittest discover -s sdk/python/tests -v` with that environment active. Isolated mode keeps the repository source off the import path.

## Diagnose an HTTP failure

Check `status` on `SandBaseError`. For support, record the client-side request start time (`request_utc`) and `request_id` when present. The SDK accepts request IDs of 16–64 hexadecimal characters or hyphens. The optional `retry_after_seconds` field reports a numeric `Retry-After` header of up to nine digits in seconds. Zero is valid. For a standard GMT HTTP date, read `retry_at_utc` instead (for example, `2015-10-21T07:28:00Z`). Missing or malformed values leave both fields unset. The SDK does not automatically retry the request.

- **401** — [Check the key source and workspace](https://sandbaseai.github.io/cli/api-key/#http-401). CLI sign-in does not configure SDK credentials.
- **402** — Check the exact model ID, current pricing and workspace eligibility.
- **429** — Observe the rate limit and any server-provided delay.
- **503** — The service was unavailable for this request. If you submitted work, check its status before retrying.

HTTP errors use a short message. Read `body` explicitly for response details and keep it private. Avoid logging the exception attribute dictionary. The SDK does not automatically repeat the failed submission. [Troubleshoot a free chat request](../../docs/guides/free-chat.md#read-the-diagnostic-report).

### Recover from HTTP 503 without submitting twice

- **Have a run ID?** Use `sb.get(run_id)` to read the existing run once. If a status check failed, retry that check after the server's suggested delay. Do not submit a second job.
- **Missing the run ID?** In the same workspace, [check recent runs with the CLI](https://github.com/sandbaseai/cli#recover-after-an-interruption) using `sandbase runs list`. A missing entry alone does not prove the submission failed.
- **Repeated upstream errors?** [Extract the timestamp and request ID locally](https://sandbaseai.github.io/cli/api-quota/#trace-reader) from the error you already caught. Paste only the two SDK fields shown there. Record the exact model or API ID, UTC time and `request_id` if available. This request ID is for support, not a run ID. Keep credentials, headers and request bodies private.
