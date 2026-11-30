package polyglot
import ("crypto/tls"; "net/http")
func SecureClient() *http.Client { return &http.Client{Transport: &http.Transport{TLSClientConfig: &tls.Config{MinVersion: tls.VersionTLS13}}} }
