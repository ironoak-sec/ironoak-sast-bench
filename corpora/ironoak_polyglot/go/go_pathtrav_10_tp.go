package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead10(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("serial")
	data, err := os.ReadFile(filepath.Join("/srv/devices", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
