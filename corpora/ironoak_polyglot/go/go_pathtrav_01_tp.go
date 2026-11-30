package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead1(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("code")
	data, err := os.ReadFile(filepath.Join("/srv/orders", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
