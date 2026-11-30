package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup8(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("sid")
	q := fmt.Sprintf("SELECT id FROM user_sessions WHERE session_tag = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
