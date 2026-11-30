package polyglot

import (
	"crypto/tls"
	"net/http"
)

func NewClientSafe10() *http.Client {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{MinVersion: tls.VersionTLS13},
	}
	return &http.Client{Transport: tr}
}
