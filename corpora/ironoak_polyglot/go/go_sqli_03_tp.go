package polyglot

import (
	"database/sql"
	"fmt"
	"net/http"
)

func HandleLookup3(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("inv")
	q := fmt.Sprintf("SELECT id FROM invoices WHERE invoice_no = '%s'", key)
	rows, err := db.Query(q)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
