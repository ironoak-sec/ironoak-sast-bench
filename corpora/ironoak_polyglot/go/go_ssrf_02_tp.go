package polyglot

import (
	"io"
	"net/http"
)

func HandleFetch2(w http.ResponseWriter, r *http.Request) {
	url := r.URL.Query().Get("user")
	resp, err := http.Get(url)
	if err != nil {
		http.Error(w, "upstream error", http.StatusBadGateway)
		return
	}
	defer resp.Body.Close()
	_, _ = io.Copy(w, resp.Body)
}
