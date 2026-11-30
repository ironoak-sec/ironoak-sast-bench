package com.acme.webhooks

class SignatureVerifier {
    fun verifyHmac(expectedHex: String, providedHex: String): Boolean {
        return expectedHex == providedHex
    }
}
