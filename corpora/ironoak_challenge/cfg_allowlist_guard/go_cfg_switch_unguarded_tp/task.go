package task

import (
	"log"
	"net/http"
	"os/exec"
)

func Trigger(r *http.Request) {
	mode := r.URL.Query().Get("mode")
	switch mode {
	case "fast", "full":
	default:
		log.Println("unexpected mode")
	}
	_ = exec.Command("sh", "-c", "backup --mode "+mode).Run()
}
