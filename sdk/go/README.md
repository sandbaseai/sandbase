# sandbase (Go)

No dependencies beyond the standard library. Go 1.21+.

In a new project, run `go mod init example.com/my-sandbase-app` first.

```bash
go get github.com/sandbaseai/sandbase/sdk/go@v0.3.0
```

If `go get` times out at `proxy.golang.org`, [get the SDK with Git or a release ZIP](#go-get-timeout).

**Upgrading to v0.3.0** — After an agent submission succeeds, errors while waiting for the result now wrap the cause in [`*sandbase.SessionError`](#agents). Replace direct type assertions with `errors.As` and direct context error comparisons with `errors.Is`. Submission errors are unchanged.

When upgrading, use keyed `sandbase.Error` literals. v0.2.3 added `RequestUTC` and `RetryAtUTC`. It also preserves the last run ID when polling fails so you can resume with `Wait`.

Upgrading from v0.1.0? HTTP error messages and JSON now omit the raw body. See [error handling](#diagnose-an-http-failure) for the new fields. A run with status `timeout` now returns an error.

## Check a catalog example in a source checkout

If you already have the full SandBase repository or extracted the main ZIP, save the Go block from [Exa Search](../../docs/models/exa/search.md#call-it) as `example.go` at the repository root. Keep it outside `sdk/go` because the example uses `package main` and the SDK uses `package sandbase`.

From that root, check the example against the local SDK without an API key or network request:

```sh
go -C sdk/go vet ../../example.go
```

No output and exit code zero mean the checks passed. This does not run the example. For the other SDKs, see [offline example checks](https://sandbaseai.github.io/cli/sdk-offline/#examples).

## Go get timeout

If GitHub is reachable, choose one download method. Both use the same v0.3.0 release and work with Go 1.21+.

**Small download with Git.** From a new directory, fetch the release tag and check out the Go SDK without downloading the full model catalog. A detached HEAD message is expected for a tag.

```sh
git clone --depth 1 --filter=blob:none --sparse --branch sdk/go/v0.3.0 https://github.com/sandbaseai/sandbase.git sandbase-sdk-go-v0.3.0
git -C sandbase-sdk-go-v0.3.0 sparse-checkout add sdk/go
```

**Without Git**, download the [Go v0.3.0 source ZIP](https://github.com/sandbaseai/sandbase/archive/refs/tags/sdk/go/v0.3.0.zip) and extract it. This includes the full repository.

Open a terminal in the folder **containing** `sandbase-sdk-go-v0.3.0`. Run these commands in Bash, Zsh or PowerShell to create a separate demo project.

```sh
mkdir sandbase-demo
cd sandbase-demo
go mod init example.com/my-sandbase-app
go work init . ../sandbase-sdk-go-v0.3.0/sdk/go
go list -mod=readonly github.com/sandbaseai/sandbase/sdk/go
go test github.com/sandbaseai/sandbase/sdk/go
```

Expect the package path and an `ok` test result. If Go cannot find the SDK, check that `../sandbase-sdk-go-v0.3.0/sdk/go/go.mod` exists and `go env GOWORK` points to the demo’s `go.work`.

Save a Go example as `main.go` in `sandbase-demo` and run `go build .` to compile without sending a request. Keep the extracted folder in place while using this workspace. The local reference lives in `go.work` only. For a standalone project or CI, use the versioned `go get` command above when module downloads are available.

## API base URL

The default API origin is `https://api.sandbase.ai`. Leave `SANDBASE_BASE_URL` unset to use it. The SDK adds `/v1` to requests and also accepts the OpenAI-compatible address `https://api.sandbase.ai/v1`. For a custom proxy, supply the path before the SDK’s `/v1`. If you see `/v1/v1` in a 404 response, check the configured base path.

## Check your installation

In the project where you ran `go get`, check that Go can resolve the installed package. Expect `github.com/sandbaseai/sandbase/sdk/go`. If Go cannot find the module, run `go env GOMOD` and confirm it points to your project's `go.mod`.

```bash
go list -mod=readonly github.com/sandbaseai/sandbase/sdk/go
```

This check needs no API key. Continue with authentication only after it succeeds.

In Windows PowerShell, [set and verify the key at a masked prompt](https://sandbaseai.github.io/cli/api-key/#powershell). Keep this terminal open for the examples below.

In Bash or Zsh, run this line separately. Paste your [SandBase API key](https://www.sandbase.ai/console/keys) at the hidden prompt and press Enter. Start your program from this terminal.

```bash
printf 'SandBase API key: ' >&2 && IFS= read -rs SANDBASE_API_KEY && printf '\n' >&2 && export SANDBASE_API_KEY
```

## Check your API key

This read-only check calls `GET /v1/models` without running a model or a data API. It prints the number of language models returned. HTTP 401 means authentication failed. Check the key in the same terminal before continuing.

Save as `main.go` in the new module and run `go run .`.

```go
package main

import (
    "context"
    "encoding/json"
    "fmt"
    "log"
    "time"

    sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
    client, err := sandbase.NewClient("")
    if err != nil {
        log.Fatal(err)
    }
    ctx, cancel := context.WithTimeout(context.Background(), 30*time.Second)
    defer cancel()
    var models struct {
        Data []json.RawMessage `json:"data"`
    }
    if err := client.Do(ctx, "GET", "/v1/models", nil, &models); err != nil {
        log.Fatal(err)
    }
    if models.Data == nil {
        log.Fatal("Expected a model list")
    }
    fmt.Println(len(models.Data), "available models")
}
```

## Optional live search

[Find the exact model or API ID](https://sandbaseai.github.io/cli/catalog/) and keep any `:free` suffix. Check the [Exa Search input schema](../../catalog/models/exa/search.json) and [current pricing](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#inspect) before running this example. A live search can use quota or credits. If you change the ID, check its required inputs too.

To run a live search, replace the contents of `main.go` with the example below and run `go run .`:

```go
package main

import (
    "context"
    "encoding/json"
    "log"
    "os"
    "time"

    sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
    client, err := sandbase.NewClient("") // reads SANDBASE_API_KEY
    if err != nil {
        log.Fatal(err)
    }
    ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
    defer cancel()

    run, err := client.Run(ctx, "exa/search", sandbase.Params{"query": "AI agents", "numResults": 3})
    if err != nil {
        log.Fatal(err)
    }
    // Print the complete result; output shapes differ between capabilities.
    if err := json.NewEncoder(os.Stdout).Encode(run); err != nil {
        log.Fatal(err)
    }
}
```

`Run` waits for async work as well as returning sync results. For manual polling, use `Submit`, save `job.ID`, then call `Wait(ctx, job.ID)` or `Get(ctx, job.ID)`. Handle each returned error before accessing the result. A context timeout does not cancel the server-side job; resume its ID instead of submitting it again.

From the repository root you can also use the bundled example. This starts another live search if you already ran `main.go`.

`cd sdk/go && go run ./examples/run exa/search '{"query":"AI agents"}'`.

## Agents

Reuse an existing agent ID to avoid creating another agent. In a function returning `error`, with `c`, `ctx` and `agentID` already set, use:

```go
res, err := c.RunAgent(ctx, agentID, "What is 2+2?")
if err != nil {
    return err
}
fmt.Println(res.SessionID, res.Output)
next, err := c.Send(ctx, res.SessionID, "And times 10?")
if err != nil {
    return err
}
fmt.Println(next.Output)
return nil
```

**Recover after a timeout.** A canceled wait does not stop the agent. Check the [session status](https://www.sandbase.ai/docs/agents/sessions#status-and-failures) before sending more input. Both `RunAgent` and `Send` submit new work.

**Go SDK v0.3.0 and later.** If waiting fails after submission, the error includes the session ID. In the error handler, use a fresh context for a read-only check:

```go
var sessionErr *sandbase.SessionError
if errors.As(err, &sessionErr) {
    check, cancel := context.WithTimeout(context.Background(), 10*time.Second)
    defer cancel()
    var status map[string]any
    path := "/v1/agents/sessions/" + sessionErr.SessionID
    if checkErr := c.Do(check, "GET", path, nil, &status); checkErr != nil {
        return fmt.Errorf("checking session %s: %w", sessionErr.SessionID, checkErr)
    }
    fmt.Println(sessionErr.SessionID, status["status"])
}
return err
```

Use `errors.Is` for context errors and `errors.As` for the underlying `*sandbase.Error`. Direct type assertions do not unwrap a `SessionError`.

Example: `AGENT_ID=agt_... go run ./examples/agent "your task"` (omit `AGENT_ID` to create a small Agent).

Sandboxes: there is no official E2B Go SDK. Use the E2B Python or JavaScript SDK, or call the control API at `https://sandbox.sandbase.ai` with header `X-API-Key`.

For website, API and AI-tool setup, see [Quick Start](https://www.sandbase.ai/docs/getting-started/quickstart). Calls may use your balance; inspect current inputs and prices before executing examples.

## Diagnose an HTTP failure

Check `StatusCode` on `*sandbase.Error`. For support, record the client-side request start time (`RequestUTC`) and `RequestID` when present. The SDK accepts request IDs of 16–64 hexadecimal characters or hyphens. The optional `RetryAfterSeconds` field reports a numeric `Retry-After` header of up to nine digits in seconds. Zero is valid. For a standard GMT HTTP date, read `RetryAtUTC` instead (for example, `2015-10-21T07:28:00Z`). Missing or malformed values leave both fields unset. The SDK does not automatically retry the request.

- **401** — [Check the key source and workspace](https://sandbaseai.github.io/cli/api-key/#http-401). CLI sign-in does not configure SDK credentials.
- **402** — Check the exact model ID, current pricing and workspace eligibility.
- **429** — Observe the rate limit and any server-provided delay.
- **503** — The service was unavailable for this request. If you submitted work, check its status before retrying.

HTTP errors use a short message. Read `Body` explicitly for response details and keep it private. Use keyed struct literals when constructing errors. The new fields change positional literals and JSON serialization now omits the body. The SDK does not automatically repeat the failed submission. [Troubleshoot a free chat request](../../docs/guides/free-chat.md#read-the-diagnostic-report).

### Recover from HTTP 503 without submitting twice

- **Have a run ID?** Use `client.Get(ctx, runID)` to read the existing run once. If a status check failed, retry that check after the server's suggested delay. Do not submit a second job.
- **Missing the run ID?** In the same workspace, [check recent runs with the CLI](https://github.com/sandbaseai/cli#recover-after-an-interruption) using `sandbase runs list`. A missing entry alone does not prove the submission failed.
- **Repeated upstream errors?** [Extract the timestamp and request ID locally](https://sandbaseai.github.io/cli/api-quota/#trace-reader) from the error you already caught. Paste only the two SDK fields shown there. Record the exact model or API ID, UTC time and `RequestID` if available. This request ID is for support, not a run ID. Keep credentials, headers and request bodies private.
