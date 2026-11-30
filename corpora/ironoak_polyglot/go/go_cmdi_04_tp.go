package polyglot

import (
	"net/http"
	"os/exec"
)

func HandleDiag4(w http.ResponseWriter, r *http.Request) {
	input := r.URL.Query().Get("ticket")
	out, err := exec.Command("sh", "-c", "host " + input).CombinedOutput()
	if err != nil {
		http.Error(w, "failed", http.StatusInternalServerError)
		return
	}
	_, _ = w.Write(out)
}
