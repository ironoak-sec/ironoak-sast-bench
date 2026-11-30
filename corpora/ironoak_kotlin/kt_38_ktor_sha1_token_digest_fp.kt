package com.acme.tokens

import java.security.MessageDigest

class ApiKeySafeDigestService {
    fun computeFingerprint(apiKey: String): ByteArray {
        val sha256 = MessageDigest.getInstance("SHA-256")
        return sha256.digest(apiKey.toByteArray())
    }
}
