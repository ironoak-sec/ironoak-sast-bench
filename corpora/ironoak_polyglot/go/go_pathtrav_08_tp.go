package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead8(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("sid")
	data, err := os.ReadFile(filepath.Join("/srv/sessions", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
