package polyglot

import (
	"crypto/tls"
	"net/http"
)

func NewClient3() *http.Client {
	tr := &http.Transport{
		TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
	}
	return &http.Client{Transport: tr}
}
