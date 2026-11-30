package polyglot

import (
	"crypto/sha256"
	"encoding/hex"
)

func DigestSafe6(secret string) string {
	sum := sha256.Sum256([]byte(secret))
	return hex.EncodeToString(sum[:])
}
