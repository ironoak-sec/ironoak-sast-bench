package files

import (
	"html"
	"net/http"
	"os"
)

func Download(w http.ResponseWriter, r *http.Request) {
	safe := html.EscapeString(r.URL.Query().Get("file"))
	data, _ := os.ReadFile("/srv/uploads/" + safe)
	_, _ = w.Write(data)
}
