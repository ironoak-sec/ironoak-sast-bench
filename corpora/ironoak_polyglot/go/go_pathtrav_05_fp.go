package polyglot

import (
	"net/http"
	"os"
	"path/filepath"
	"strings"
)

func HandleReadSafe5(w http.ResponseWriter, r *http.Request) {
	base := "/srv/shipments"
	clean := filepath.Base(r.URL.Query().Get("track"))
	full := filepath.Join(base, clean)
	if !strings.HasPrefix(full, base+string(filepath.Separator)) {
		http.Error(w, "forbidden", http.StatusForbidden)
		return
	}
	data, err := os.ReadFile(full)
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_, _ = w.Write(data)
}
