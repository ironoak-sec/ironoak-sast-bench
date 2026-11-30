package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead5(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("track")
	data, err := os.ReadFile(filepath.Join("/srv/shipments", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
