package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup4(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("ticket")
	q := fmt.Sprintf("SELECT id FROM support_tickets WHERE ticket_key = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
