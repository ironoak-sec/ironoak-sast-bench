package com.acme.webhooks

import java.security.MessageDigest

class SignatureSafeVerifier {
    fun verifyHmac(expectedHex: String, providedHex: String): Boolean {
        return MessageDigest.isEqual(
            expectedHex.toByteArray(Charsets.UTF_8),
            providedHex.toByteArray(Charsets.UTF_8)
        )
    }
}
