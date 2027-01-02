# sandbase (TypeScript / JavaScript)

No runtime dependencies. Node.js 18+ (use a currently supported LTS release), Deno or Bun. Keep your API key in server-side code, never in a public browser bundle.

## Install from source

`@sandbaseai/sdk` is not published to npm yet. If npm is unavailable, [build JavaScript offline](#build-javascript-offline). For a new checkout, run the full block below. From an existing repository root, start at `git sparse-checkout add sdk/typescript` for a sparse checkout or `cd sdk/typescript` for a full checkout.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/sandbaseai/sandbase.git
cd sandbase
git sparse-checkout add sdk/typescript
cd sdk/typescript
npm ci
npm run build
```

## Build JavaScript offline

If `npm ci` times out or you have no registry access, check `node --version`. The offline build uses [stripTypeScriptTypes](https://nodejs.org/api/module.html#modulestriptypescripttypescode-options), available in Node.js 22.13+ on the 22.x line and from 23.2 onward. The regular npm build supports Node.js 18+. Download and extract the [SandBase ZIP](https://github.com/sandbaseai/sandbase/archive/refs/heads/main.zip) or use an existing checkout. Start in `sandbase-main` or the repository root. If `npm ci` failed and you are still in `sdk/typescript`, skip the first line.

```sh
cd sdk/typescript
node --test --import ./build-offline.mjs test/client.test.mjs
```

Expect `dist/index.js` and zero failed tests. No API key or network is needed after download. Some Node versions print an experimental warning. The script removes type annotations without type checking or generating declarations. Use the normal npm build for TypeScript projects.

Save a [catalog example](https://sandbaseai.github.io/cli/catalog/#sdk) as `example.mjs` in this directory. Keep the import from `./dist/index.js`. Run `node --check example.mjs` to check syntax without sending a request. Executing live examples may use credits.

## API base URL

The default API origin is `https://api.sandbase.ai`. Leave `SANDBASE_BASE_URL` unset to use it. The SDK adds `/v1` to requests and also accepts the OpenAI-compatible address `https://api.sandbase.ai/v1`. For a custom proxy, supply the path before the SDK’s `/v1`. If you see `/v1/v1` in a 404 response, check the configured base path.

## Check your installation

From `sdk/typescript`, check the built JavaScript export. Expect `SandBase`. If Node reports `ERR_MODULE_NOT_FOUND`, check the working directory and rerun the build. If PowerShell blocks `npm.ps1`, use `npm.cmd ci` and `npm.cmd run build`.

```bash
node --input-type=module -e "import { SandBase } from './dist/index.js'; console.log(SandBase.name)"
```

This check needs no API key. Continue with authentication only after it succeeds.

In Windows PowerShell, [set and verify the key at a masked prompt](https://sandbaseai.github.io/cli/api-key/#powershell). Keep this terminal open for the examples below.

In Bash or Zsh, run this line separately. Paste your [SandBase API key](https://www.sandbase.ai/console/keys) at the hidden prompt and press Enter. Start your program from this terminal.

```bash
printf 'SandBase API key: ' >&2 && IFS= read -rs SANDBASE_API_KEY && printf '\n' >&2 && export SANDBASE_API_KEY
```

## Check your API key

This read-only check calls `GET /v1/models` without running a model or a data API. It prints the number of language models returned. HTTP 401 means authentication failed. Check the key in the same terminal before continuing.

Save as `check.mjs` in `sdk/typescript` after building, then run `node check.mjs`.

```js
import { SandBase } from "./dist/index.js";

const sb = new SandBase({ requestTimeoutMs: 30000 });
const { data } = await sb.request("GET", "/v1/models");
if (!Array.isArray(data)) throw new Error("Expected a model list");
console.log(data.length, "available models");
```

## Optional live search

[Find the exact model or API ID](https://sandbaseai.github.io/cli/catalog/) and keep any `:free` suffix. Check the [Exa Search input schema](../../catalog/models/exa/search.json) and [current pricing](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#inspect) before running this example. A live search can use quota or credits. If you change the ID, check its required inputs too.

Save the following example as `example.mjs` in that directory, then run `node example.mjs`. In an existing TypeScript project, you can instead copy [`src/index.ts`](src/index.ts) to `sandbase.ts` and import `./sandbase.js` using your project's TypeScript build.

For production, pin the repository to a reviewed commit. For other ways to use SandBase, see [Quick Start](https://www.sandbase.ai/docs/getting-started/quickstart) or [CLI / MCP](https://github.com/sandbaseai/cli).

```js
import { SandBase } from "./dist/index.js";

const sb = new SandBase();

// Any capability, sync or async: run() resolves with the finished result
const r = await sb.run("exa/search", { query: "AI agents", numResults: 3 });
console.log(r.output ?? r.outputs);
```

## Optional video generation

Running this separate example creates a billable video job. [Check the video price and inputs](https://sandbaseai.github.io/cli/?model=bytedance%2Fseedance%2F2.5%2Ftext-to-video#inspect) first. Save it as `video.mjs` next to `example.mjs` and run `node video.mjs` only if you want a video.

```js
import { SandBase } from "./dist/index.js";

const sb = new SandBase();
const job = await sb.submit("bytedance/seedance/2.5/text-to-video", { prompt: "a cat surfing", duration: 4 });
const video = await sb.wait(job.id, { timeoutMs: 900_000 });
console.log(video.outputs?.[0]?.url, await sb.cost(job.id));
```

## Timeouts and errors

`new SandBase({ requestTimeoutMs: 60_000 })` limits each HTTP request, including reading the response. The default is 300 seconds. `wait(id, { timeoutMs: 900_000 })` separately limits polling between requests; an in-flight request is bounded by `requestTimeoutMs`.

HTTP failures and request timeouts throw `SandBaseError`. A timeout does not cancel server-side work: check your run history, then resume with `get(id)` or `wait(id)` instead of blindly submitting again. The client does not automatically retry billable submissions.

For LLM streaming, use an OpenAI-compatible client with base URL `https://api.sandbase.ai/v1`.

## Agents

```ts
const agent = await sb.createAgent({ model: "deepseek/deepseek-v4-flash", instructions: "Answer briefly." });
const r = await sb.runAgent(agent.id, "What is 2+2?");   // { sessionId, status, output, turn }
const r2 = await sb.send(r.sessionId, "And times 10?");
```

After submission, `runAgent` and `send` attach `sessionId` to a `SandBaseError` if waiting fails. In your catch block, save `error.sessionId` when present and read the [session status](https://www.sandbase.ai/docs/agents/sessions#status-and-failures) with `await sb.request("GET", "/v1/agents/sessions/" + error.sessionId)`. A timeout does not cancel the turn. Calling `send` again submits new input.

To invoke an existing HTTP Service separately, use `await sb.invokeService(serviceId, "What is 7+7?")`.

## Sandboxes

Use the official E2B SDK (`npm install e2b`) with `E2B_API_URL=https://sandbox.sandbase.ai`, `E2B_DOMAIN=sandbox.sandbase.ai` and your SandBase key as `E2B_API_KEY`. See [`examples/sandbox/typescript`](../../examples/sandbox/typescript/hello-sandbox.mjs).

## Diagnose an HTTP failure

Check `status` on `SandBaseError`. For support, record the client-side request start time (`requestUtc`) and `requestId` when present. The SDK accepts request IDs of 16–64 hexadecimal characters or hyphens. The optional `retryAfterSeconds` field reports a numeric `Retry-After` header of up to nine digits in seconds. Zero is valid. For a standard GMT HTTP date, read `retryAtUtc` instead (for example, `2015-10-21T07:28:00Z`). Missing or malformed values leave both fields unset. The SDK does not automatically retry the request.

- **401** — [Check the key source and workspace](https://sandbaseai.github.io/cli/api-key/#http-401). CLI sign-in does not configure SDK credentials.
- **402** — Check the exact model ID, current pricing and workspace eligibility.
- **429** — Observe the rate limit and any server-provided delay.
- **503** — The service was unavailable for this request. If you submitted work, check its status before retrying.

HTTP errors use a short message. Read `body` explicitly for response details and keep it private. The body is non-enumerable and omitted from JSON serialization. The SDK does not automatically repeat the failed submission. [Troubleshoot a free chat request](../../docs/guides/free-chat.md#read-the-diagnostic-report).

### Recover from HTTP 503 without submitting twice

- **Have a run ID?** Use `await sb.get(runId)` to read the existing run once. If a status check failed, retry that check after the server's suggested delay. Do not submit a second job.
- **Missing the run ID?** In the same workspace, [check recent runs with the CLI](https://github.com/sandbaseai/cli#recover-after-an-interruption) using `sandbase runs list`. A missing entry alone does not prove the submission failed.
- **Repeated upstream errors?** [Extract the timestamp and request ID locally](https://sandbaseai.github.io/cli/api-quota/#trace-reader) from the error you already caught. Paste only the two SDK fields shown there. Record the exact model or API ID, UTC time and `requestId` if available. This request ID is for support, not a run ID. Keep credentials, headers and request bodies private.
