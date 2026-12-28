package main

import (
	"context"
	"fmt"
	"io"
	"net/http"
	"os"
	"strings"
	"time"
)

// One observation per attempt. The independent schedule supplies the denominator.
func check(ctx context.Context, client *http.Client, url string) (string, int) {
	req, err := http.NewRequestWithContext(ctx, "GET", url, nil)
	if err != nil {
		return "request", 3
	}
	res, err := client.Do(req)
	if err != nil {
		return "transport", 3
	}
	defer res.Body.Close()
	if res.StatusCode != 200 {
		return fmt.Sprintf("http-%d", res.StatusCode), 3
	}
	raw, err := io.ReadAll(io.LimitReader(res.Body, 65))
	if err != nil {
		return "read", 3
	}
	if len(raw) > 64 {
		return "oversize", 1
	}
	need := map[string]bool{"101": true, "102": true, "103": true}
	for _, s := range strings.Split(strings.TrimSuffix(string(raw), "\n"), "\n") {
		if !need[s] {
			return "invalid", 1
		}
		delete(need, s)
	}
	if len(need) > 0 {
		return "incomplete", 1
	}
	return "complete", 0
}
func main() {
	if len(os.Args) != 2 {
		fmt.Fprintln(os.Stderr, "usage: observer URL")
		os.Exit(2)
	}
	start := time.Now()
	ctx, cancel := context.WithTimeout(context.Background(), 2*time.Second)
	verdict, code := check(ctx, &http.Client{CheckRedirect: func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse }}, os.Args[1])
	cancel()
	fmt.Printf("verdict=%s elapsed_ms=%d\n", verdict, time.Since(start).Milliseconds())
	os.Exit(code)
}
