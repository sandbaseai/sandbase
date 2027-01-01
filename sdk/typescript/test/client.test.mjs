import { test } from "node:test";
import assert from "node:assert/strict";
import { SandBase, SandBaseError } from "../dist/index.js";

function fakeFetch(routes) {
  return async (url, init) => {
    const path = new URL(url).pathname;
    const handler = routes[`${init.method} ${path}`];
    if (!handler) return new Response("not found", { status: 404 });
    const { status = 200, body } = handler(init.body ? JSON.parse(init.body) : undefined);
    return new Response(JSON.stringify(body), { status });
  };
}

test("accepts the official OpenAI base without changing proxy prefixes", async () => {
  const client = new SandBase({ apiKey: "demo", baseUrl: "https://api.sandbase.ai/v1/",
    fetch: fakeFetch({ "POST /v1/run": () => ({ body: { status: "completed" } }) }) });
  assert.equal(client.baseUrl, "https://api.sandbase.ai");
  await client.submit("demo/test");
  assert.equal(new SandBase({ apiKey: "demo", baseUrl: "https://proxy.example/v1/" }).baseUrl, "https://proxy.example/v1");
});

test("run waits for async capability", async () => {
  let polls = 0;
  const sb = new SandBase({
    apiKey: "sk-test",
    baseUrl: "https://x.test",
    fetch: fakeFetch({
      "POST /v1/run": (b) => {
        assert.equal(b.model, "app-store/search");
        assert.equal(b.term, "notes");
        return { body: { id: "r1", status: "pending" } };
      },
      "GET /v1/run/r1": () => ({ body: ++polls < 2 ? { id: "r1", status: "processing" } : { id: "r1", status: "completed", outputs: [{ data: 1 }] } }),
    }),
  });
  const run = await sb.run("app-store/search", { term: "notes" }, { intervalMs: 10 });
  assert.equal(run.status, "completed");
  assert.deepEqual(run.outputs, [{ data: 1 }]);
});

test("failed runs and HTTP errors reject", async () => {
  const sb = new SandBase({
    apiKey: "k",
    baseUrl: "https://x.test",
    fetch: fakeFetch({
      "POST /v1/run": (b) => (b.model === "bad" ? { status: 400, body: { error: "validation" } } : { body: { id: "r2", status: "failed" } }),
    }),
  });
  await assert.rejects(sb.run("m"), SandBaseError);
  await assert.rejects(sb.run("bad"), (e) => e instanceof SandBaseError && e.status === 400);
});

test("agent output preserves content order within each message and excludes previous turns", async () => {
  const message = (...texts) => ({ type: "message", role: "assistant", content: texts.map(text => ({ type: "output_text", text })) });
  const sb = new SandBase({ apiKey: "test-key", baseUrl: "https://x.test", fetch: fakeFetch({
    "POST /v1/agents/sessions": () => ({ body: { id: "s1" } }),
    "GET /v1/agents/sessions/s1/turns": () => ({ body: { data: [{ id: "t1", status: "completed" }] } }),
    "GET /v1/agents/sessions/s1/items": () => ({ body: { data: [
      message("third", "fourth"), message("first", "second"),
      { type: "message", role: "user", content: [] }, message("old"),
    ] } }),
  }) });
  assert.equal((await sb.runAgent("a1", "hello")).output, "first\nsecond\nthird\nfourth");
});

test("request timeout aborts a stalled fetch without retrying the submission", async () => {
  let calls = 0;
  const sb = new SandBase({ apiKey: "test-key", requestTimeoutMs: 20, fetch: async (_url, init) => {
    calls++;
    return new Promise((_resolve, reject) => init.signal.addEventListener("abort", () => reject(new Error("aborted")), { once: true }));
  } });
  await assert.rejects(sb.submit("example"), error => error instanceof SandBaseError && /timed out.*check run history/.test(error.message));
  assert.equal(calls, 1);
});

test("request timeout also covers a stalled response body", async () => {
  const sb = new SandBase({ apiKey: "test-key", requestTimeoutMs: 20, fetch: async (_url, init) => ({
    ok: true, status: 200,
    text: () => new Promise((_resolve, reject) => init.signal.addEventListener("abort", () => reject(new Error("aborted")), { once: true })),
  }) });
  await assert.rejects(sb.get("r1"), /timed out/);
});

test("successful requests clear their abort timer", async () => {
  let signal;
  const sb = new SandBase({ apiKey: "test-key", requestTimeoutMs: 10, fetch: async (_url, init) => {
    signal = init.signal;
    return new Response(JSON.stringify({ id: "r1", status: "completed" }));
  } });
  await sb.get("r1");
  await new Promise(resolve => setTimeout(resolve, 30));
  assert.equal(signal.aborted, false);
});

test("rejects invalid request timeouts", () => {
  for (const requestTimeoutMs of [0, -1, NaN, Infinity, 2_147_483_648]) {
    assert.throws(() => new SandBase({ apiKey: "test-key", requestTimeoutMs }), /requestTimeoutMs/);
  }
});

test("a server timeout rejects with the terminal run after one poll", async () => {
  let polls = 0;
  const sb = new SandBase({ apiKey: "test", baseUrl: "https://x.test", fetch: fakeFetch({
    "POST /v1/run": () => ({ body: { id: "r1", status: "pending" } }),
    "GET /v1/run/r1": () => {
      assert.equal(++polls, 1);
      return { body: { id: "r1", status: "timeout" } };
    },
  }) });
  await assert.rejects(sb.run("example"), e =>
    e instanceof SandBaseError && e.body.id === "r1" && e.body.status === "timeout");
  assert.equal(polls, 1);
});

test("HTTP diagnostics keep raw response text out of logs and never retry", async () => {
  for (const [id, delay, valid] of [
    ["102f487c-e4a3-49d1-8087-eeb508c1cc59", "0", true],
    ["unexpected response", "-1", false],
    ["unexpected response", "Wed, 21 Oct 2015 07:28:00 GMT", false],
    ["unexpected response", "Fri, 31 Feb 2023 07:28:00 GMT", false],
    ["unexpected response", "Thu, 21 Oct 2015 07:28:00 GMT", false],
    ["unexpected response", "Wed, 21 Oct 2015 07:28:00 GMT private", false],
    ["AAAAAAAAAAAAAAAAB", "-1", false],
    ["1234-AAAAAAAAAAAAAAAAB", "-1", false],
    ["aaaaaaaaaaaaaaaB", "-1", false],
    ["aaaaaaaaaaaaaaaaB", "tomorrow", false],
  ]) {
    let calls = 0;
    const client = new SandBase({ apiKey: "aaaaaaaaaaaaaaaaB", fetch: async () => {
      calls++;
      return new Response("private-response", {status: 503, headers: {"X-Request-ID": id, "Retry-After": delay}});
    }});
    await assert.rejects(client.request("POST", "/v1/run"), e => {
      assert.equal(e.body, "private-response");
      assert.equal(e.status, 503);
      assert.equal(new Date(e.requestUtc).toISOString(), e.requestUtc.replace("Z", ".000Z"));
      assert.equal(e.requestId, valid ? id : undefined);
      assert.equal(e.retryAfterSeconds, valid ? 0 : undefined);
      assert.equal(e.retryAtUtc, delay === "Wed, 21 Oct 2015 07:28:00 GMT" ? "2015-10-21T07:28:00Z" : undefined);
      assert.match(e.message, /Service unavailable/);
      assert.doesNotMatch(String(e) + JSON.stringify(e), /private-response|aaaaaaaaaaaaaaaa/);
      return true;
    });
    assert.equal(calls, 1);
  }
});

test("trim pasted keys and reject malformed credentials without echoing them", () => {
  assert.equal(new SandBase({ apiKey: " demo-key\r\n" }).apiKey, "demo-key");
  for (const apiKey of ["  ", "demo\nkey", "Bearer demo", "demo\0key", "demo\u200bkey"]) {
    assert.throws(() => new SandBase({ apiKey }), err => err instanceof SandBaseError && !err.message.includes("demo"));
  }
});

test("402 directs free chat users to safe diagnostic fields without exposing the response", async () => {
  const client = new SandBase({ apiKey: "private-key", fetch: async () =>
    new Response("private-response", { status: 402, headers: { "X-Request-ID": "123456789abcdef0" } })
  });
  await assert.rejects(client.chat("demo/chat:free", []), e => {
    assert.equal(e.status, 402);
    assert.equal(e.requestId, "123456789abcdef0");
    assert.ok(e.requestUtc);
    assert.match(e.message, /requestUtc and requestId/);
    assert.ok(e.message.includes("/free-models/#http-402"));
    assert.doesNotMatch(e.message, /private/);
    return true;
  });
});

test("wait stops at the deadline and retains the last result without a late poll", async () => {
  for (const intervalMs of [2000, 125]) {
    let now = 0;
    let polls = 0;
    const sb = new SandBase({ apiKey: "test" });
    sb.get = async () => {
      polls++;
      now += 250;
      return { id: "r1", status: "processing" };
    };
    const clock = Date.now;
    const timer = globalThis.setTimeout;
    try {
      Date.now = () => now;
      globalThis.setTimeout = (resolve, ms) => {
        assert.equal(ms, Math.min(intervalMs, 250));
        now = 510;
        resolve();
      };
      await assert.rejects(sb.wait("r1", { timeoutMs: 500, intervalMs }), e =>
        e instanceof SandBaseError && e.body.id === "r1" && e.body.status === "processing");
      assert.equal(polls, 1);
    } finally {
      Date.now = clock;
      globalThis.setTimeout = timer;
    }
  }
});

test("resume after a polling failure preserves HTTP details or the network cause", async () => {
  for (const failure of [new SandBaseError("HTTP 503", 503, { private: true }, "trace"), new TypeError("offline")]) {
    const sb = new SandBase({ apiKey: "test" });
    let posts = 0, polls = 0;
    sb.submit = async () => {
      posts++;
      return { id: "r1", status: "pending" };
    };
    sb.get = async id => {
      assert.equal(id, "r1");
      polls++;
      if (failure instanceof TypeError && polls === 1) return { id, status: "processing" };
      if (polls === (failure instanceof TypeError ? 2 : 1)) throw failure;
      return { id, status: "completed" };
    };
    const error = await sb.run("demo", {}, { intervalMs: 0 }).catch(e => e);
    assert.ok(error instanceof SandBaseError);
    assert.equal(error.runId, "r1");
    if (failure instanceof SandBaseError) {
      assert.equal(error, failure);
      assert.equal(error.runStatus, "pending");
      assert.equal(error.requestId, "trace");
      assert.deepEqual(error.body, { private: true });
    } else {
      assert.equal(error.cause, failure);
      assert.equal(error.runStatus, "processing");
    }
    assert.equal((await sb.wait(error.runId)).status, "completed");
    assert.equal(posts, 1);
  }
});

test("send ignores stale history and detects a new turn on a full page", async () => {
  const path = "/v1/agents/sessions/ses_test";
  let reads = 0, posts = 0;
  const sb = new SandBase({ apiKey: "demo", baseUrl: "https://x.test", fetch: fakeFetch({
    [`GET ${path}/turns`]: () => {
      const latest = ++reads < 3 ? 20 : 21;
      return { body: { data: Array.from({ length: 20 }, (_, i) => ({ id: String(latest - i), status: "completed" })) } };
    },
    [`POST ${path}/events`]: () => { posts++; return { body: {} }; },
    [`GET ${path}`]: () => ({ body: { status: "running" } }),
    [`GET ${path}/items`]: () => ({ body: { data: [] } }),
  }) });
  const result = await sb.send("ses_test", "next", { intervalMs: 1, timeoutMs: 500 });
  assert.equal(result.turn.id, "21");
  assert.equal(posts, 1);
});

test("send reads across tool calls without including the previous answer", async () => {
  const message = text => ({ type: "message", role: "assistant", content: [{ type: "output_text", text }] });
  let sent = false;
  const pages = [
    { data: [message("end"), ...Array(49).fill({ type: "tool_call" })], has_more: true, last_id: "x+y" },
    { data: [message("start"), { type: "message", role: "user" }, message("old")], has_more: true },
  ];
  const sb = new SandBase({ apiKey: "demo", fetch: async url => {
    const { pathname, searchParams } = new URL(url);
    if (pathname.endsWith("/events")) {
      sent = true;
      return Response.json({});
    }
    if (pathname.endsWith("/turns")) return Response.json({ data: sent ? [{ id: "t1", status: "completed" }] : [] });
    assert.equal(searchParams.get("after"), pages.length === 2 ? null : "x+y");
    return Response.json(pages.shift());
  } });
  assert.equal((await sb.send("ses_test", "next")).output, "start\nend");
});

test("agent polling preserves session ID and cause without resubmitting", async () => {
  for (const failure of [new TypeError("network"), new SandBaseError("busy", 503)]) {
    const sb = new SandBase({ apiKey: "demo" });
    const methods = [];
    sb.request = async method => {
      methods.push(method);
      if (method === "POST") return { id: "ses_test" };
      throw failure;
    };
    await assert.rejects(sb.runAgent("agt_test", "hello"), error => {
      assert.ok(error instanceof SandBaseError);
      assert.equal(error.sessionId, "ses_test");
      assert.equal(error.runId, undefined);
      assert.equal(failure instanceof SandBaseError ? error : error.cause, failure);
      return true;
    });
    assert.deepEqual(methods, ["POST", "GET"]);
  }
});

test("session ID is attached after submission, including a follow-up timeout", async () => {
  const sb = new SandBase({ apiKey: "demo" });
  sb.request = async () => { throw new SandBaseError("rejected", 400); };
  await assert.rejects(sb.runAgent("agt_test", "hello"), e => e.status === 400 && !e.sessionId);
  const methods = [];
  sb.request = async method => { methods.push(method); return {}; };
  await assert.rejects(sb.send("ses_test", "next", { timeoutMs: 0 }), { sessionId: "ses_test" });
  assert.deepEqual(methods, ["GET", "POST", "GET", "GET"]);
});
