package polyglot
import ("net/http"; "os"; "path/filepath")
func HandleRead(w http.ResponseWriter, r *http.Request) {
	d, _ := os.ReadFile(filepath.Join("/srv/docs", r.URL.Query().Get("f")))
	_, _ = w.Write(d)
}
