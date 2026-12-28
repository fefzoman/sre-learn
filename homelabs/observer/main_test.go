package main

import (
	"context"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
	"time"
)

func TestVerdicts(t *testing.T) {
	for _, tc := range []struct {
		body         string
		status, code int
	}{
		{"103\n101\n102", 200, 0}, {"101\n102\n103\n", 200, 0}, {"101\n102\n102\n", 200, 1}, {"101\n", 200, 1}, {"", 200, 1}, {strings.Repeat("1", 80), 200, 1}, {"101\n102\n103\n", 503, 3}} {
		s := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { w.WriteHeader(tc.status); w.Write([]byte(tc.body)) }))
		_, code := check(context.Background(), s.Client(), s.URL)
		s.Close()
		if code != tc.code {
			t.Fatalf("got %d, need %d", code, tc.code)
		}
	}
}
func TestTimeout(t *testing.T) {
	s := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { <-r.Context().Done() }))
	defer s.Close()
	ctx, cancel := context.WithTimeout(context.Background(), 100*time.Millisecond)
	defer cancel()
	if _, code := check(ctx, s.Client(), s.URL); code != 3 || ctx.Err() != context.DeadlineExceeded {
		t.Fatalf("code %d, context %v", code, ctx.Err())
	}
}
