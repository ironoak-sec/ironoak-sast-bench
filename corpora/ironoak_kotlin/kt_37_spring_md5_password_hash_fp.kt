package com.acme.auth

import javax.crypto.SecretKeyFactory
import javax.crypto.spec.PBEKeySpec

class PasswordSafeHasher {
    fun hashPassword(password: String, salt: ByteArray): ByteArray {
        val spec = PBEKeySpec(password.toCharArray(), salt, 310_000, 256)
        val factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
        return factory.generateSecret(spec).encoded
    }
}
