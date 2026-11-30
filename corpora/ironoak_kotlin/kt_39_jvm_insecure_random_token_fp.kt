package com.acme.recovery

import java.security.SecureRandom
import java.util.Base64

class ResetTokenSafeGenerator {
    private val rng = SecureRandom()

    fun nextResetCode(): String {
        val bytes = ByteArray(32)
        rng.nextBytes(bytes)
        return Base64.getUrlEncoder().withoutPadding().encodeToString(bytes)
    }
}
