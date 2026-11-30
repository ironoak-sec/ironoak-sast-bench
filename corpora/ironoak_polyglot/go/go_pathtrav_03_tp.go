package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead3(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("inv")
	data, err := os.ReadFile(filepath.Join("/srv/invoices", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
