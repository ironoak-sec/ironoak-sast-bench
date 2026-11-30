package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup6(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("slug")
	q := fmt.Sprintf("SELECT id FROM audit_reports WHERE report_slug = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
