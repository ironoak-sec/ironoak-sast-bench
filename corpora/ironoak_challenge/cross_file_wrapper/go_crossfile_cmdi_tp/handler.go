package app

import "net/http"

func DiagHandler(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	out, _ := RunHostCheck(host)
	_, _ = w.Write(out)
}
