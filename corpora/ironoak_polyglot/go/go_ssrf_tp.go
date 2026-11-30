package polyglot
import ("io"; "net/http")
func HandleSSRF(w http.ResponseWriter, r *http.Request) {
	resp, err := http.Get(r.URL.Query().Get("u"))
	if err == nil { defer resp.Body.Close(); _, _ = io.Copy(w, resp.Body) }
}
