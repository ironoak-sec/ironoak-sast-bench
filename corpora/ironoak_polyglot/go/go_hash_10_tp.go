package polyglot

import (
	"crypto/md5"
	"encoding/hex"
)

func Digest10(secret string) string {
	sum := md5.Sum([]byte(secret))
	return hex.EncodeToString(sum[:])
}
