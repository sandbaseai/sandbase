package sandbase

import (
	"context"
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"strings"
	"sync/atomic"
	"testing"
	"time"
)

func TestOfficialVersionPrefix(t *testing.T) {
	for input, want := range map[string]string{
		DefaultBaseURL + "/v1/":     DefaultBaseURL,
		DefaultBaseURL + "/v1":      DefaultBaseURL,
		"https://proxy.example/v1/": "https://proxy.example/v1",
	} {
		t.Setenv("SANDBASE_BASE_URL", input)
		c, err := NewClient("demo")
		if err != nil {
			t.Fatal(err)
		}
		if c.BaseURL != want {
			t.Errorf("got %s, want %s", c.BaseURL, want)
		}
	}
}

func TestRunWaitsForAsyncCapability(t *testing.T) {
	var polls int32
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("Authorization") != "Bearer sk-test" {
			w.WriteHeader(http.StatusUnauthorized)
			return
		}
		switch {
		case r.Method == http.MethodPost && r.URL.Path == "/v1/run":
			var body map[string]any
			_ = json.NewDecoder(r.Body).Decode(&body)
			if body["model"] != "app-store/search" || body["term"] != "notes" {
				t.Errorf("unexpected body %v", body)
			}
			_, _ = w.Write([]byte(`{"id":"r1","model":"app-store/search","status":"pending"}`))
		case r.Method == http.MethodGet && r.URL.Path == "/v1/run/r1":
			if atomic.AddInt32(&polls, 1) < 2 {
				_, _ = w.Write([]byte(`{"id":"r1","status":"processing"}`))
				return
			}
			_, _ = w.Write([]byte(`{"id":"r1","status":"completed","outputs":[{"data":{"ok":true}}]}`))
		default:
			w.WriteHeader(http.StatusNotFound)
		}
	}))
	defer srv.Close()

	c := &Client{APIKey: "sk-test", BaseURL: srv.URL, HTTPClient: srv.Client()}
	ctx, cancel := context.WithTimeout(context.Background(), 20*time.Second)
	defer cancel()
	run, err := c.Run(ctx, "app-store/search", Params{"term": "notes"})
	if err != nil {
		t.Fatal(err)
	}
	if run.Status != "completed" || run.Outputs[0]["data"].(map[string]any)["ok"] != true {
		t.Fatalf("unexpected run %+v", run)
	}
}

func TestRunReturnsErrorForFailedRunAndHTTPError(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path == "/v1/run" {
			var body map[string]any
			_ = json.NewDecoder(r.Body).Decode(&body)
			if body["model"] == "bad" {
				w.WriteHeader(http.StatusBadRequest)
				_, _ = w.Write([]byte(`{"error":"parameter validation failed"}`))
				return
			}
			_, _ = w.Write([]byte(`{"id":"r2","status":"failed","error":{"type":"upstream_error","message":"x"}}`))
		}
	}))
	defer srv.Close()
	c := &Client{APIKey: "k", BaseURL: srv.URL, HTTPClient: srv.Client()}

	if _, err := c.Run(context.Background(), "m", nil); err == nil {
		t.Fatal("expected failed-run error")
	} else if e, ok := err.(*Error); !ok || e.Run == nil || e.Run.ID != "r2" {
		t.Fatalf("unexpected error %#v", err)
	}
	if _, err := c.Run(context.Background(), "bad", nil); err == nil {
		t.Fatal("expected HTTP error")
	} else if e, ok := err.(*Error); !ok || e.StatusCode != http.StatusBadRequest {
		t.Fatalf("unexpected error %#v", err)
	}
}

func TestServerTimeoutStopsPolling(t *testing.T) {
	var polls int32
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Method == http.MethodPost {
			_, _ = w.Write([]byte(`{"id":"r1","status":"pending"}`))
			return
		}
		atomic.AddInt32(&polls, 1)
		_, _ = w.Write([]byte(`{"id":"r1","status":"timeout"}`))
	}))
	defer srv.Close()
	c := &Client{APIKey: "test", BaseURL: srv.URL, HTTPClient: srv.Client()}
	ctx, cancel := context.WithTimeout(context.Background(), 3*time.Second)
	defer cancel()
	run, err := c.Run(ctx, "example", Params{})
	failure, ok := err.(*Error)
	if !ok || run == nil || failure.Run != run || run.Status != "timeout" || atomic.LoadInt32(&polls) != 1 {
		t.Fatalf("expected a terminal timeout after one poll, got run=%+v err=%v", run, err)
	}
}

func TestHTTPDiagnostics(t *testing.T) {
	for _, tc := range []struct {
		id, delay string
		valid     bool
	}{
		{"102f487c-e4a3-49d1-8087-eeb508c1cc59", "0", true},
		{"unexpected response", "-1", false},
		{"unexpected response", "Wed, 21 Oct 2015 07:28:00 GMT", false},
		{"unexpected response", "Fri, 31 Feb 2023 07:28:00 GMT", false},
		{"unexpected response", "Thu, 21 Oct 2015 07:28:00 GMT", false},
		{"unexpected response", "Wed, 21 Oct 2015 07:28:00 GMT private", false},
		{"AAAAAAAAAAAAAAAAB", "-1", false},
		{"1234-AAAAAAAAAAAAAAAAB", "-1", false},
		{"aaaaaaaaaaaaaaaB", "-1", false},
		{"aaaaaaaaaaaaaaaaB", "tomorrow", false},
	} {
		var calls int32
		srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
			atomic.AddInt32(&calls, 1)
			w.Header().Set("X-Request-ID", tc.id)
			w.Header().Set("Retry-After", tc.delay)
			w.WriteHeader(503)
			_, _ = w.Write([]byte("private-response"))
		}))
		client, _ := NewClient("aaaaaaaaaaaaaaaaB")
		client.BaseURL = srv.URL
		err := client.Do(context.Background(), "POST", "/v1/run", nil, nil)
		srv.Close()
		failure, ok := err.(*Error)
		if !ok || failure.StatusCode != 503 || failure.Body != "private-response" || atomic.LoadInt32(&calls) != 1 {
			t.Fatal("missing failure or unexpected retry")
		}
		if _, err := time.Parse("2006-01-02T15:04:05Z", failure.RequestUTC); err != nil {
			t.Fatal("missing UTC request time")
		}
		if failure.Error() != "sandbase: HTTP 503: Service unavailable. Check run history before resubmitting." {
			t.Fatal("unexpected public message")
		}
		wantDate := ""
		if tc.delay == "Wed, 21 Oct 2015 07:28:00 GMT" {
			wantDate = "2015-10-21T07:28:00Z"
		}
		if failure.RetryAtUTC != wantDate {
			t.Fatal("unexpected retry date")
		}
		if tc.valid {
			if failure.RequestID != tc.id || failure.RetryAfterSeconds == nil || *failure.RetryAfterSeconds != 0 {
				t.Fatal("lost response headers")
			}
		} else if failure.RequestID != "" || failure.RetryAfterSeconds != nil {
			t.Fatal("unexpected metadata")
		}
		raw, _ := json.Marshal(failure)
		var fields map[string]any
		if json.Unmarshal(raw, &fields) != nil || fields["Body"] != nil {
			t.Fatal("serialized raw body")
		}
	}
}

func TestPastedKey(t *testing.T) {
	t.Setenv("SANDBASE_API_KEY", " demo-key\r\n")
	c, err := NewClient("")
	if err != nil || c.APIKey != "demo-key" {
		t.Fatal("expected trimmed key")
	}
	for _, key := range []string{"  ", "demo\nkey", "Bearer demo", "demo\x00key", "demo\u200bkey"} {
		if _, err := NewClient(key); err == nil || strings.Contains(err.Error(), "demo") {
			t.Fatal("expected redacted key error")
		}
	}
}

func TestFreeChatPaymentHint(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("X-Request-ID", "123456789abcdef0")
		w.WriteHeader(http.StatusPaymentRequired)
		_, _ = w.Write([]byte("private-response"))
	}))
	defer srv.Close()
	client := &Client{APIKey: "private-key", BaseURL: srv.URL, HTTPClient: srv.Client()}
	_, err := client.Chat(context.Background(), "demo/chat:free", nil, nil)
	e, ok := err.(*Error)
	if !ok || e.RequestUTC == "" || e.RequestID != "123456789abcdef0" ||
		!strings.Contains(e.Error(), "RequestUTC and RequestID") ||
		!strings.Contains(e.Error(), "/free-models/#http-402") || strings.Contains(e.Error(), "private") {
		t.Fatal("expected private 402 recovery guidance")
	}
}

func TestRunKeepsLastResultOnPollError(t *testing.T) {
	for _, tc := range []struct {
		status string
		polls  int32
	}{{"pending", 1}, {"processing", 2}} {
		t.Run(tc.status, func(t *testing.T) {
			var submits, polls int32
			srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
				if r.Method == http.MethodPost {
					atomic.AddInt32(&submits, 1)
					_, _ = w.Write([]byte(`{"id":"r1","status":"pending"}`))
					return
				}
				if atomic.AddInt32(&polls, 1) < tc.polls {
					_, _ = w.Write([]byte(`{"id":"r1","status":"processing"}`))
					return
				}
				http.Error(w, "unavailable", http.StatusServiceUnavailable)
			}))
			defer srv.Close()
			c := &Client{APIKey: "test", BaseURL: srv.URL, HTTPClient: srv.Client()}
			ctx, cancel := context.WithTimeout(context.Background(), 8*time.Second)
			defer cancel()
			run, err := c.Run(ctx, "example", nil)
			failure, ok := err.(*Error)
			if !ok || failure.StatusCode != 503 || run == nil || run.ID != "r1" || run.Status != tc.status {
				t.Fatalf("expected last result and original HTTP error, got run=%+v err=%v", run, err)
			}
			if atomic.LoadInt32(&submits) != 1 || atomic.LoadInt32(&polls) != tc.polls {
				t.Fatal("unexpected retry")
			}
		})
	}
}

func TestResumeAfterDisconnectedPoll(t *testing.T) {
	var submits int32
	var online atomic.Bool
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Method == http.MethodPost {
			atomic.AddInt32(&submits, 1)
			_, _ = w.Write([]byte(`{"id":"r1","status":"pending"}`))
			return
		}
		if !online.Load() {
			panic(http.ErrAbortHandler)
		}
		if r.Method != http.MethodGet || r.URL.Path != "/v1/run/r1" {
			http.NotFound(w, r)
			return
		}
		_, _ = w.Write([]byte(`{"id":"r1","status":"completed"}`))
	}))
	defer srv.Close()
	c := &Client{APIKey: "test", BaseURL: srv.URL, HTTPClient: srv.Client()}
	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()
	run, err := c.Run(ctx, "example", nil)
	if err == nil || run == nil || run.ID != "r1" {
		t.Fatalf("lost submission after disconnect: run=%+v err=%v", run, err)
	}
	online.Store(true)
	done, err := c.Wait(ctx, run.ID)
	if err != nil || done == nil || done.Status != "completed" || atomic.LoadInt32(&submits) != 1 {
		t.Fatalf("expected recovery without resubmission: run=%+v err=%v", done, err)
	}
}

func TestSendRollingTurnPage(t *testing.T) {
	var posts atomic.Int32
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		switch r.Method + " " + r.URL.Path {
		case "GET /v1/agents/sessions/ses_test/turns":
			if posts.Load() == 0 {
				w.Write([]byte(`{"data":[{"id":"t2","status":"completed"},{"id":"t1"}]}`))
			} else {
				w.Write([]byte(`{"data":[{"id":"t3","status":"completed"},{"id":"t2"}]}`))
			}
		case "POST /v1/agents/sessions/ses_test/events":
			posts.Add(1)
			w.Write([]byte("{}"))
		case "GET /v1/agents/sessions/ses_test/items":
			w.Write([]byte(`{"data":[]}`))
		default:
			http.NotFound(w, r)
		}
	}))
	defer server.Close()
	c, err := NewClient("demo")
	if err != nil {
		t.Fatal(err)
	}
	c.BaseURL = server.URL
	result, err := c.Send(context.Background(), "ses_test", "next")
	if err != nil {
		t.Fatal(err)
	}
	if result.Turn["id"] != "t3" || posts.Load() != 1 {
		t.Fatalf("turn %v, posts %d", result.Turn, posts.Load())
	}
}

func TestPagedOutputStopsAtUser(t *testing.T) {
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		switch r.URL.Query().Get("after") {
		case "":
			w.Write([]byte(`{"data":[{"type":"message","role":"assistant","content":[{"type":"output_text","text":"end"}]},{"type":"tool_call"}],"has_more":true,"last_id":"x+y"}`))
		case "x+y":
			w.Write([]byte(`{"data":[{"type":"message","role":"assistant","content":[{"type":"output_text","text":"one"},{"type":"output_text","text":"two"}]},{"type":"message","role":"user"},{"type":"message","role":"assistant","content":[{"type":"output_text","text":"old"}]}],"has_more":true}`))
		default:
			http.NotFound(w, r)
		}
	}))
	defer server.Close()
	c, err := NewClient("demo")
	if err != nil {
		t.Fatal(err)
	}
	c.BaseURL = server.URL
	got, err := c.latestOutput(context.Background(), "ses_test")
	if err != nil || got != "one\ntwo\nend" {
		t.Fatalf("output %q, err %v", got, err)
	}
}

func TestSessionRecoveryAfterSubmission(t *testing.T) {
	for _, mode := range []string{"cancel", "http", "send", "rejected"} {
		t.Run(mode, func(t *testing.T) {
			ctx, cancel := context.WithCancel(context.Background())
			defer cancel()
			var posts atomic.Int32
			server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
				switch r.Method + " " + r.URL.Path {
				case "POST /v1/agents/sessions", "POST /v1/agents/sessions/ses_test/events":
					posts.Add(1)
					if mode == "rejected" {
						http.Error(w, "private", 400)
						return
					}
					w.Write([]byte(`{"id":"ses_test"}`))
				case "GET /v1/agents/sessions/ses_test/turns":
					if posts.Load() == 0 {
						w.Write([]byte(`{"data":[]}`))
						return
					}
					if mode == "cancel" {
						cancel()
						return
					}
					http.Error(w, "private", 503)
				default:
					http.NotFound(w, r)
				}
			}))
			defer server.Close()
			c, err := NewClient("demo")
			if err != nil {
				t.Fatal(err)
			}
			c.BaseURL = server.URL
			if mode == "send" {
				_, err = c.Send(ctx, "ses_test", "test")
			} else {
				_, err = c.RunAgent(ctx, "agt_test", "test")
			}
			if posts.Load() != 1 || err == nil || strings.Contains(err.Error(), "private") {
				t.Fatalf("posts=%d err=%v", posts.Load(), err)
			}
			var session *SessionError
			var failure *Error
			if mode == "rejected" {
				if errors.As(err, &session) || !errors.As(err, &failure) || failure.StatusCode != 400 {
					t.Fatal(err)
				}
				return
			}
			if !errors.As(err, &session) || session.SessionID != "ses_test" || !strings.Contains(err.Error(), "ses_test") {
				t.Fatal(err)
			}
			if mode == "cancel" {
				if !errors.Is(err, context.Canceled) {
					t.Fatal(err)
				}
			} else if !errors.As(err, &failure) || failure.StatusCode != 503 {
				t.Fatal(err)
			}
		})
	}
}

func TestSessionDeadlineAfterCreation(t *testing.T) {
	c, err := NewClient("demo")
	if err != nil {
		t.Fatal(err)
	}
	c.BaseURL = "http://127.0.0.1:1"
	ctx, cancel := context.WithDeadline(context.Background(), time.Now().Add(-time.Second))
	defer cancel()
	_, err = c.finishTurn(ctx, "ses_existing", nil)
	var session *SessionError
	if !errors.Is(err, context.DeadlineExceeded) || !errors.As(err, &session) || session.SessionID != "ses_existing" {
		t.Fatal(err)
	}
}
