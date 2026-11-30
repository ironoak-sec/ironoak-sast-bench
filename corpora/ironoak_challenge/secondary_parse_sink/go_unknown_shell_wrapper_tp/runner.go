package worker

import "net/http"

type Bus interface {
	Invoke(script string) error
}

func PurgeTenant(bus Bus, r *http.Request) error {
	tenant := r.URL.Query().Get("tenant")
	script := "rm -rf /var/cache/tenants/" + tenant + " && echo done"
	return bus.Invoke(script)
}
