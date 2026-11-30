package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe2(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("user")
	rows, err := db.Query("SELECT id FROM accounts WHERE username = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
