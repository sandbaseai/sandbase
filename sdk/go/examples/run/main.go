// Command run calls any SandBase capability and prints the finished result.
//
//	go run ./examples/run exa/search '{"query":"AI agents","numResults":3}'
//	go run ./examples/run app-store/search '{"term":"notes"}'
package main

import (
	"context"
	"encoding/json"
	"fmt"
	"os"
	"regexp"
	"strings"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

var runID = regexp.MustCompile(`^[a-zA-Z0-9][a-zA-Z0-9_-]{0,127}$`)

func main() {
	resume := len(os.Args) >= 2 && os.Args[1] == "--resume"
	if len(os.Args) < 2 || len(os.Args) > 3 ||
		(resume && (len(os.Args) != 3 || !runID.MatchString(os.Args[2]))) ||
		(!resume && strings.HasPrefix(os.Args[1], "-")) {
		fmt.Fprintln(os.Stderr, "usage: run <model> ['<json params>'] or run --resume <run_id>")
		os.Exit(1)
	}
	params := sandbase.Params{}
	if !resume && len(os.Args) > 2 {
		if err := json.Unmarshal([]byte(os.Args[2]), &params); err != nil {
			fmt.Fprintln(os.Stderr, "params must be a JSON object:", err)
			os.Exit(1)
		}
	}
	c, err := sandbase.NewClient("")
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	var run *sandbase.RunResult
	if resume {
		run, err = c.Wait(ctx, os.Args[2])
		if err == nil && (run.Status == "failed" || run.Status == "timeout") {
			err = &sandbase.Error{Run: run}
		}
	} else {
		run, err = c.Run(ctx, os.Args[1], params)
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		if run != nil && !run.Done() && runID.MatchString(run.ID) {
			fmt.Fprintf(os.Stderr, "Check this run without resubmitting: go run ./examples/run --resume %s\n", run.ID)
		}
		os.Exit(2)
	}
	out, _ := json.MarshalIndent(run, "", "  ")
	fmt.Println(string(out))
}
