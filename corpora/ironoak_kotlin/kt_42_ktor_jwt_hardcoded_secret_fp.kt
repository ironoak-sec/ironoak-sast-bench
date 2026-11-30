package com.acme.security

import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

class JwtSafeSigner {
    private val jwtSecret: String = System.getenv("JWT_SIGNING_SECRET")
        ?: error("JWT_SIGNING_SECRET environment variable is required")

    fun sign(payload: ByteArray): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(jwtSecret.toByteArray(), "HmacSHA256"))
        return mac.doFinal(payload)
    }
}
