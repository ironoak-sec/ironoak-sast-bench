package polyglot

import (
	"io"
	"net/http"
)

func HandleFetchSafe10(w http.ResponseWriter, r *http.Request) {
	resp, err := http.Get("https://telemetry.internal/health")
	if err != nil {
		http.Error(w, "upstream error", http.StatusBadGateway)
		return
	}
	defer resp.Body.Close()
	_, _ = io.Copy(w, resp.Body)
}
