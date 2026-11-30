package polyglot
import ("database/sql"; "net/http")
func HandleSQLiSafe(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	rows, err := db.Query("SELECT id FROM orders WHERE code = $1", r.URL.Query().Get("code"))
	if err == nil { _ = rows.Close() }
	w.WriteHeader(200)
}
