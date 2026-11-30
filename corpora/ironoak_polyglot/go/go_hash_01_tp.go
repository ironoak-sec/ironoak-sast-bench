package polyglot

import (
	"crypto/md5"
	"encoding/hex"
)

func Digest1(secret string) string {
	sum := md5.Sum([]byte(secret))
	return hex.EncodeToString(sum[:])
}
