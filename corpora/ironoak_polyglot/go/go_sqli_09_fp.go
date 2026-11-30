package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe9(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("hook")
	rows, err := db.Query("SELECT id FROM webhook_logs WHERE hook_name = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
