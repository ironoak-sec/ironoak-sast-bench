package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe4(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("ticket")
	rows, err := db.Query("SELECT id FROM support_tickets WHERE ticket_key = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
