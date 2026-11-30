package polyglot
import ("io"; "net/http")
func HandleSSRFSafe(w http.ResponseWriter, _ *http.Request) {
	resp, err := http.Get("https://api.internal/health")
	if err == nil { defer resp.Body.Close(); _, _ = io.Copy(w, resp.Body) }
}
