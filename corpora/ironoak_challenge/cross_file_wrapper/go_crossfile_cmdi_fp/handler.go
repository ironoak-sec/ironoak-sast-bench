package app

import "net/http"

func DiagHandler(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	out, _ := RunHostCheckSafe(host)
	_, _ = w.Write(out)
}
