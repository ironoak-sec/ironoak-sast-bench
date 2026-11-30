package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead6(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("slug")
	data, err := os.ReadFile(filepath.Join("/srv/reports", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
