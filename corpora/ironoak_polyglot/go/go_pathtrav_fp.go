package polyglot
import ("net/http"; "os"; "path/filepath"; "strings")
func HandleReadSafe(w http.ResponseWriter, r *http.Request) {
	base := "/srv/docs"
	full := filepath.Join(base, filepath.Base(r.URL.Query().Get("f")))
	if !strings.HasPrefix(full, base+string(filepath.Separator)) { return }
	d, _ := os.ReadFile(full)
	_, _ = w.Write(d)
}
