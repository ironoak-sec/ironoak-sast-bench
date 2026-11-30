package com.acme.security

import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

class JwtSigner {
    private val jwtSecret = "prod-jwt-signing-secret-9f8e7d6c5b4a3210fedcba9876543210"

    fun sign(payload: ByteArray): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(jwtSecret.toByteArray(), "HmacSHA256"))
        return mac.doFinal(payload)
    }
}
