package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe3(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("inv")
	rows, err := db.Query("SELECT id FROM invoices WHERE invoice_no = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
