package polyglot
import ("database/sql"; "fmt"; "net/http")
func HandleSQLi(db *sql.DB, w http.ResponseWriter, r *http.Request) {
	q := fmt.Sprintf("SELECT id FROM orders WHERE code = '%s'", r.URL.Query().Get("code"))
	rows, err := db.Query(q); if err == nil { _ = rows.Close() }
	w.WriteHeader(200)
}
