package polyglot
import ("net/http"; "os/exec")
func HandleCMDi(w http.ResponseWriter, r *http.Request) {
	out, _ := exec.Command("sh", "-c", "host "+r.URL.Query().Get("h")).CombinedOutput()
	_, _ = w.Write(out)
}
