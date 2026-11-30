package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead7(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("sku")
	data, err := os.ReadFile(filepath.Join("/srv/catalog", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
