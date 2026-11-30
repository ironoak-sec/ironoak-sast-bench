package polyglot

import (
	"database/sql"
	"net/http"
)

func HandleLookupSafe1(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	key := r.URL.Query().Get("code")
	rows, err := db.Query("SELECT id FROM orders WHERE order_code = $1", key)
	if err != nil {
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	defer rows.Close()
	w.WriteHeader(http.StatusOK)
}
