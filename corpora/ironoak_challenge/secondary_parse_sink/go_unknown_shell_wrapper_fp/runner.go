package worker

import "net/http"

type Bus interface {
	Invoke(script string) error
}

func HealthCheck(bus Bus, _ *http.Request) error {
	return bus.Invoke("echo ok && uptime")
}
