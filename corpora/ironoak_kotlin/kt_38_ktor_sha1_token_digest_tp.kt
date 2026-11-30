package com.acme.tokens

import java.security.MessageDigest

class ApiKeyDigestService {
    fun computeFingerprint(apiKey: String): ByteArray {
        val sha1 = MessageDigest.getInstance("SHA-1")
        return sha1.digest(apiKey.toByteArray())
    }
}
