package polyglot

import (
	"net/http"
	"os/exec"
)

func HandleDiagSafe6(w http.ResponseWriter, r *http.Request) {
	allowed := map[string]string{"primary": "analytics.internal", "backup": "backup.analytics.internal"}
	target, ok := allowed[r.URL.Query().Get("slug")]
	if !ok {
		http.Error(w, "bad target", http.StatusBadRequest)
		return
	}
	out, err := exec.Command("/usr/bin/host", target).CombinedOutput()
	if err != nil {
		http.Error(w, "failed", http.StatusInternalServerError)
		return
	}
	_, _ = w.Write(out)
}
