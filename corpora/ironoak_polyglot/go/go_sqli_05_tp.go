package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup5(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("track")
	q := fmt.Sprintf("SELECT id FROM shipments WHERE tracking_id = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
