// SandBase client for Node 18+, Deno, Bun and browsers (global fetch). No dependencies.
//
//   import { SandBase } from "./sandbase.js";              // copied source; see README
//   const sb = new SandBase();                               // SANDBASE_API_KEY
//   const r = await sb.run("exa/search", { query: "AI agents" });

export const VERSION = "0.1.0";
export const DEFAULT_BASE_URL = "https://api.sandbase.ai";
const TERMINAL = new Set(["completed", "succeeded", "failed", "timeout", "cancelled", "canceled"]);

export interface RunResult {
  id: string;
  model?: string;
  status: string;
  output?: unknown;
  outputs?: Array<Record<string, unknown>>;
  error?: string | { type?: string; message?: string };
}

export interface SubmitOptions {
  /** Only values listed in the model's catalog record ("sync" | "async"). */
  mode?: string;
  /** Async image/video/audio only. */
  webhookUrl?: string;
}

export interface WaitOptions {
  timeoutMs?: number;
  intervalMs?: number;
  maxIntervalMs?: number;
}

const httpHints: Partial<Record<number, string>> = {
  400: "Check the input schema.",
  401: "Check your API key and workspace. https://sandbaseai.github.io/cli/api-key/#http-401",
  402: "Check the exact model ID, pricing and workspace eligibility. For :free requests, share only requestUtc and requestId (if available). https://sandbaseai.github.io/cli/free-models/#http-402",
  429: "Wait for the rate limit to reset.",
  503: "Service unavailable. Check run history before resubmitting.",
};

export class SandBaseError extends Error {
  status?: number;
  body?: unknown;
  requestUtc?: string;
  requestId?: string;
  retryAfterSeconds?: number;
  retryAtUtc?: string;
  /** Resume interrupted polling with client.wait(error.runId). */
  runId?: string;
  /** Check this session before sending more input after a turn error. */
  sessionId?: string;
  runStatus?: string;

  constructor(message: string, status?: number, body?: unknown,
              requestId?: string, retryAfterSeconds?: number, requestUtc?: string) {
    super(message);
    this.status = status;
    this.body = body;
    this.requestUtc = requestUtc;
    this.requestId = requestId;
    this.retryAfterSeconds = retryAfterSeconds;
    this.name = "SandBaseError";
    // Keep the raw response available for explicit handling, outside normal logs.
    Object.defineProperty(this, "body", { enumerable: false });
  }
}

export interface ClientOptions {
  apiKey?: string;
  baseUrl?: string;
  fetch?: typeof fetch;
  /** Timeout for each HTTP request, including reading its response body. Default: 300 seconds. */
  requestTimeoutMs?: number;
}

const env = (k: string): string | undefined =>
  (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env?.[k];

export class SandBase {
  readonly apiKey: string;
  readonly baseUrl: string;
  private readonly fetchImpl: typeof fetch;
  private readonly requestTimeoutMs: number;

  constructor(opts: ClientOptions = {}) {
    const key = (opts.apiKey ?? env("SANDBASE_API_KEY"))?.trim();
    if (!key) throw new SandBaseError("missing API key: pass apiKey or set SANDBASE_API_KEY. CLI sign-in alone does not set this variable. https://sandbaseai.github.io/cli/api-key/#format");
    if (!/^[!-~]+$/.test(key))
      throw new SandBaseError("Invalid API key. Provide only the key on one line without spaces or a Bearer prefix. https://sandbaseai.github.io/cli/api-key/#format");
    this.apiKey = key;
    const base = (opts.baseUrl ?? env("SANDBASE_BASE_URL") ?? DEFAULT_BASE_URL).replace(/\/+$/, "");
    this.baseUrl = base === DEFAULT_BASE_URL + "/v1" ? DEFAULT_BASE_URL : base;
    this.fetchImpl = opts.fetch ?? fetch;
    this.requestTimeoutMs = opts.requestTimeoutMs ?? 300_000;
    if (!Number.isFinite(this.requestTimeoutMs) || this.requestTimeoutMs <= 0 || this.requestTimeoutMs > 2_147_483_647)
      throw new SandBaseError("requestTimeoutMs must be a positive number no greater than 2147483647");
  }

  /** Call any endpoint, e.g. request("POST", "/v1/chat/completions", {...}). */
  async request<T = unknown>(method: string, path: string, body?: unknown, headers: Record<string, string> = {}): Promise<T> {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.requestTimeoutMs);
    try {
      const started = Date.now();
      const res = await this.fetchImpl(this.baseUrl + path, {
        method,
        signal: controller.signal,
        headers: { Authorization: `Bearer ${this.apiKey}`, "Content-Type": "application/json", ...headers },
        body: body === undefined ? undefined : JSON.stringify(body),
      });
      const text = await res.text();
      let parsed: unknown = text;
      try {
        parsed = text ? JSON.parse(text) : undefined;
      } catch {
        /* keep text */
      }
      if (!res.ok) {
        const id = res.headers.get("X-Request-ID") ?? "";
        // Reject trace IDs that contain the key or occur within it, ignoring case.
        const key = this.apiKey.toLowerCase();
        const folded = id.toLowerCase();
        const requestId = /^[a-fA-F0-9-]{16,64}$/.test(id) &&
          !key.includes(folded) && !folded.includes(key) ? id : undefined;
        const delay = res.headers.get("Retry-After") ?? "";
        const seconds = /^[0-9]{1,9}$/.test(delay) ? Number(delay) : undefined;
        const hint = httpHints[res.status];
        const message = `HTTP ${res.status}` + (hint ? ": " + hint : "");
        const failure = new SandBaseError(message, res.status, parsed, requestId, seconds,
          new Date(started).toISOString().slice(0, 19) + "Z");
        if (delay.length === 29 && delay.endsWith(" GMT")) {
          const date = new Date(delay);
          if (date.toUTCString() === delay) failure.retryAtUtc = date.toISOString().slice(0, 19) + "Z";
        }
        throw failure;
      }
      return parsed as T;
    } catch (error) {
      if (controller.signal.aborted)
        throw new SandBaseError(`request ${method} ${path} timed out after ${this.requestTimeoutMs}ms; check run history before resubmitting work`);
      throw error;
    } finally {
      clearTimeout(timer);
    }
  }

  /** POST /v1/run. Sync capabilities return the finished run; async ones return {id, status: "pending"}. */
  submit(model: string, params: Record<string, unknown> = {}, opts: SubmitOptions = {}): Promise<RunResult> {
    return this.request<RunResult>("POST", "/v1/run", {
      model,
      ...params,
      ...(opts.mode ? { mode: opts.mode } : {}),
      ...(opts.webhookUrl ? { webhook_url: opts.webhookUrl } : {}),
    });
  }

  get(id: string): Promise<RunResult> {
    return this.request<RunResult>("GET", `/v1/run/${encodeURIComponent(id)}`);
  }

  /** Poll GET /v1/run/{id} with backoff until the run is terminal. */
  async wait(id: string, opts: WaitOptions = {}): Promise<RunResult> {
    const deadline = Date.now() + (opts.timeoutMs ?? 900_000);
    let interval = opts.intervalMs ?? 2000;
    let run: RunResult | undefined;
    try {
      for (;;) {
        run = await this.get(id);
        if (TERMINAL.has(run.status)) return run;
        if (!(await canPoll(deadline, interval))) throw new SandBaseError(`run ${id} still ${run.status}`, undefined, run);
        interval = Math.min(interval * 1.5, opts.maxIntervalMs ?? 15_000);
      }
    } catch (cause) {
      const error = cause instanceof SandBaseError ? cause :
        new SandBaseError("Polling interrupted. Resume with wait(error.runId) without resubmitting.");
      if (error !== cause) Object.defineProperty(error, "cause", { value: cause });
      error.runId = id;
      error.runStatus = run?.status;
      throw error;
    }
  }

  /** Run any capability and resolve with the finished result, sync or async. Rejects if the run failed. */
  async run(model: string, params: Record<string, unknown> = {}, opts: WaitOptions = {}): Promise<RunResult> {
    let run = await this.submit(model, params);
    if (!TERMINAL.has(run.status)) {
      try {
        run = await this.wait(run.id, opts);
      } catch (error) {
        if (error instanceof SandBaseError) error.runStatus ??= run.status;
        throw error;
      }
    }
    if (run.status === "failed" || run.status === "timeout") throw new SandBaseError(`run ${run.id} ${run.status}`, undefined, run);
    return run;
  }

  /** Billed amount of a run: GET /v1/tasks/{id}/cost. */
  cost(id: string): Promise<Record<string, unknown>> {
    return this.request("GET", `/v1/tasks/${encodeURIComponent(id)}/cost`);
  }

  /** OpenAI-compatible chat completion. For streaming use the openai SDK with baseURL. */
  chat(model: string, messages: Array<Record<string, unknown>>, extra: Record<string, unknown> = {}) {
    return this.request<Record<string, unknown>>("POST", "/v1/chat/completions", { model, messages, ...extra });
  }

  // ---------------------------------------------------------------- Agents

  /** POST /v1/agents, then wait until the version can start Sessions. */
  async createAgent(fields: { model: string; instructions?: string; name?: string; [k: string]: unknown }, idempotencyKey?: string): Promise<Agent> {
    const agent = await this.request<Agent>("POST", "/v1/agents", fields, { "Idempotency-Key": idempotencyKey ?? key() });
    return this.waitAgentReady(agent);
  }

  /** Start a Session with `input` and wait for the turn. */
  async runAgent(agentId: string, input: string, opts: WaitOptions = {}): Promise<AgentTurnResult> {
    const session = await this.request<{ id: string }>("POST", "/v1/agents/sessions", { agent_id: agentId, input }, { "Idempotency-Key": key() });
    return this.finishTurn(session.id, [], opts);
  }

  /** Send a follow-up message to a Session and wait for its turn. */
  async send(sessionId: string, input: string, opts: WaitOptions = {}): Promise<AgentTurnResult> {
    const previous = await this.turns(sessionId);
    await this.request("POST", `/v1/agents/sessions/${sessionId}/events`, { input }, { "Idempotency-Key": key() });
    return this.finishTurn(sessionId, previous, opts);
  }

  /** Invoke a Service and wait for its Run; `output` is the Session's final assistant text. */
  async invokeService(serviceId: string, input?: string, opts: WaitOptions & { idempotencyKey?: string } = {}) {
    let run = await this.request<ServiceRun>("POST", `/v1/services/${serviceId}/invoke`, input ? { input } : {}, {
      "Idempotency-Key": opts.idempotencyKey ?? key(),
    });
    const deadline = Date.now() + (opts.timeoutMs ?? 900_000);
    let interval = opts.intervalMs ?? 2000;
    while (!["succeeded", "failed", "cancelled", "canceled"].includes(run.status)) {
      if (!(await canPoll(deadline, interval))) throw new SandBaseError(`service run ${run.id} still ${run.status}`, undefined, run);
      interval = Math.min(interval * 1.5, 15_000);
      run = await this.request<ServiceRun>("GET", `/v1/services/${serviceId}/runs/${run.id}`);
    }
    if (run.session_id) run.output = await this.latestOutput(run.session_id);
    return run;
  }

  private async waitAgentReady(agent: Agent, timeoutMs = 120_000): Promise<Agent> {
    const deadline = Date.now() + timeoutMs;
    while (agent.projection_status && agent.projection_status !== "ready") {
      if (agent.projection_status === "failed" || !(await canPoll(deadline, 2000)))
        throw new SandBaseError(`agent ${agent.id} projection ${agent.projection_status}`, undefined, agent);
      agent = await this.request<Agent>("GET", `/v1/agents/${agent.id}`);
    }
    return agent;
  }

  private async turns(sessionId: string): Promise<Array<{ id: string; status: string; error?: unknown }>> {
    return (await this.request<{ data: Array<{ id: string; status: string }> }>("GET", `/v1/agents/sessions/${sessionId}/turns`)).data ?? [];
  }

  private async finishTurn(sessionId: string, previousTurns: Array<{ id: string }>, opts: WaitOptions): Promise<AgentTurnResult> {
    try {
      return await this.pollTurn(sessionId, previousTurns, opts);
    } catch (cause) {
      const error = cause instanceof SandBaseError ? cause :
        new SandBaseError("Agent polling interrupted. Check the session before sending more input.");
      if (error !== cause) Object.defineProperty(error, "cause", { value: cause });
      error.sessionId = sessionId;
      throw error;
    }
  }

  private async pollTurn(sessionId: string, previousTurns: Array<{ id: string }>, opts: WaitOptions): Promise<AgentTurnResult> {
    const deadline = Date.now() + (opts.timeoutMs ?? 900_000);
    let interval = opts.intervalMs ?? 2000;
    for (;;) {
      const turns = await this.turns(sessionId); // newest first
      // A full page rolls forward without growing.
      const isNew = turns[0]?.id && previousTurns[0]?.id
        ? turns[0].id !== previousTurns[0].id
        : turns.length > previousTurns.length;
      if (isNew && TURN_TERMINAL.has(turns[0].status)) {
        const turn = turns[0];
        if (turn.status !== "completed") throw new SandBaseError(`turn ${turn.id} ${turn.status}`, undefined, turn);
        return { sessionId, status: turn.status, output: await this.latestOutput(sessionId), turn };
      }
      const session = await this.request<{ status: string; failure?: unknown }>("GET", `/v1/agents/sessions/${sessionId}`);
      if (session.status === "failed") throw new SandBaseError(`session ${sessionId} failed`, undefined, session);
      if (!(await canPoll(deadline, interval))) throw new SandBaseError(`session ${sessionId} turn not finished`, undefined, session);
      interval = Math.min(interval * 1.5, 10_000);
    }
  }

  private async latestOutput(sessionId: string): Promise<string> {
    const path = `/v1/agents/sessions/${sessionId}/items?order=desc&limit=50`;
    const seen = new Set<string>();
    const messages: string[][] = [];
    let suffix = "";
    pages: for (;;) {
      const page = await this.request<{ data: SessionItem[]; has_more?: boolean; last_id?: string }>("GET", path + suffix);
      for (const item of page.data ?? []) {
        if (item.type === "message" && item.role === "user") break pages;
        if (item.type === "message" && item.role === "assistant")
          messages.push((item.content ?? []).filter(part => part.type === "output_text").map(part => part.text ?? ""));
      }
      if (!page.has_more) break;
      if (!page.last_id || seen.has(page.last_id)) throw new SandBaseError("Session items pagination did not advance");
      seen.add(page.last_id);
      suffix = "&after=" + encodeURIComponent(page.last_id);
    }
    return messages.reverse().flat().join("\n");
  }
}

export interface Agent {
  id: string;
  name?: string;
  model?: string;
  version?: number;
  projection_status?: string;
  [k: string]: unknown;
}

export interface AgentTurnResult {
  sessionId: string;
  status: string;
  output: string;
  turn: { id: string; status: string; [k: string]: unknown };
}

export interface ServiceRun {
  id: string;
  status: string;
  session_id?: string;
  output?: string;
  [k: string]: unknown;
}

interface SessionItem {
  type?: string;
  role?: string;
  content?: Array<{ type?: string; text?: string }>;
}

const TURN_TERMINAL = new Set(["completed", "failed", "cancelled", "canceled", "incomplete", "expired"]);
async function canPoll(deadline: number, interval: number): Promise<boolean> {
  const remaining = deadline - Date.now();
  if (remaining <= 0) return false;
  await new Promise((resolve) => setTimeout(resolve, Math.min(interval, remaining)));
  return interval < remaining && Date.now() < deadline;
}
const key = () => `sdk-${globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(16).slice(2)}`}`;

export default SandBase;
