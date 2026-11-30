package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
)

func HandleRead2(w http.ResponseWriter, r *http.Request) {
	name := r.URL.Query().Get("user")
	data, err := os.ReadFile(filepath.Join("/srv/users", name))
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
