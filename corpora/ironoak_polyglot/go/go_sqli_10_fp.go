package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe10(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("serial")
	rows, err := db.Query("SELECT id FROM fleet_devices WHERE serial_no = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
