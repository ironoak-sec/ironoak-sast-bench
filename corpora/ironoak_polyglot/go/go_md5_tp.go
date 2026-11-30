package polyglot
import ("crypto/md5"; "encoding/hex")
func HashWeak(s string) string { h := md5.Sum([]byte(s)); return hex.EncodeToString(h[:]) }
