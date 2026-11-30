package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead9(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("hook")
	data, err := os.ReadFile(filepath.Join("/srv/webhooks", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
