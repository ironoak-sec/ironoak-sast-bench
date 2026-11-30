package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe8(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("sid")
	rows, err := db.Query("SELECT id FROM user_sessions WHERE session_tag = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
