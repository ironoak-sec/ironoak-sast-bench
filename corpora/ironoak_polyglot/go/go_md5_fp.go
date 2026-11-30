package polyglot
import ("crypto/sha256"; "encoding/hex")
func HashStrong(s string) string { h := sha256.Sum256([]byte(s)); return hex.EncodeToString(h[:]) }
