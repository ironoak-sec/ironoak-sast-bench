package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup2(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("user")
	q := fmt.Sprintf("SELECT id FROM accounts WHERE username = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
