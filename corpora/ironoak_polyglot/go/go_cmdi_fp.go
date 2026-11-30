package polyglot
import ("net/http"; "os/exec")
func HandleCMDiSafe(w http.ResponseWriter, r *http.Request) {
	allowed := map[string]string{"a": "api.internal"}
	h, ok := allowed[r.URL.Query().Get("h")]; if !ok { return }
	out, _ := exec.Command("/usr/bin/host", h).CombinedOutput()
	_, _ = w.Write(out)
}
