package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe6(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("slug")
	rows, err := db.Query("SELECT id FROM audit_reports WHERE report_slug = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
