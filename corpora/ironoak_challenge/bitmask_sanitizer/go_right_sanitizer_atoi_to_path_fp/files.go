package files

import (
	"fmt"
	"net/http"
	"os"
	"strconv"
)

func DownloadInvoice(w http.ResponseWriter, r *http.Request) {
	id, err := strconv.Atoi(r.URL.Query().Get("id"))
	if err != nil {
		return
	}
	data, _ := os.ReadFile(fmt.Sprintf("/srv/invoices/inv-%d.pdf", id))
	_, _ = w.Write(data)
}
