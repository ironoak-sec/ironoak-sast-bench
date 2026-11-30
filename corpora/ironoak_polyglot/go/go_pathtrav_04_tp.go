package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead4(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("ticket")
	data, err := os.ReadFile(filepath.Join("/srv/tickets", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
