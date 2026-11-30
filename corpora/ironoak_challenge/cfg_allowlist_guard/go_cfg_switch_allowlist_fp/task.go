package task

import (
	"net/http"
	"os/exec"
)

func TriggerSafe(r *http.Request) {
	mode := r.URL.Query().Get("mode")
	switch mode {
	case "fast", "full":
	default:
		return
	}
	_ = exec.Command("sh", "-c", "backup --mode "+mode).Run()
}
