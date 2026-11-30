package polyglot

import (
	"net/http"
	"os/exec"
)

func HandleDiagSafe4(w http.ResponseWriter, r *http.Request) {
	allowed := map[string]string{"primary": "helpdesk.internal", "backup": "backup.helpdesk.internal"}
	target, ok := allowed[r.URL.Query().Get("ticket")]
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
