package polyglot

import (
	"crypto/sha256"
	"encoding/hex"
)

func DigestSafe10(secret string) string {
	sum := sha256.Sum256([]byte(secret))
	return hex.EncodeToString(sum[:])
}
