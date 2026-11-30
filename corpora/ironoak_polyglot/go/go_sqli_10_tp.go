package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup10(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("serial")
	q := fmt.Sprintf("SELECT id FROM fleet_devices WHERE serial_no = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
