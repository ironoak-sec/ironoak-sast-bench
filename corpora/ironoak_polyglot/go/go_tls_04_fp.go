package polyglot

import (
	"crypto/tls"
	"net/http"
)

func NewClientSafe4() *http.Client {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{MinVersion: tls.VersionTLS13},
	}
	return &http.Client{Transport: tr}
}
