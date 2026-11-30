package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe5(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("track")
	rows, err := db.Query("SELECT id FROM shipments WHERE tracking_id = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
