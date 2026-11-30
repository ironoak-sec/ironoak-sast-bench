package com.acme.crypto

import javax.crypto.Cipher
import javax.crypto.spec.SecretKeySpec

class TokenCipher {
    fun encryptToken(secretKey: ByteArray, plaintext: ByteArray): ByteArray {
        val cipher = Cipher.getInstance("AES/ECB/PKCS5Padding")
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(secretKey, "AES"))
        return cipher.doFinal(plaintext)
    }
}
