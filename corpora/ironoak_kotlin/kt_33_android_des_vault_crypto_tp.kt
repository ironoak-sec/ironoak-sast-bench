package com.acme.vault

import javax.crypto.Cipher
import javax.crypto.spec.SecretKeySpec

class LegacyVaultCrypto {
    fun sealRecord(keyBytes: ByteArray, data: ByteArray): ByteArray {
        val cipher = Cipher.getInstance("DES/ECB/PKCS5Padding")
        cipher.init(Cipher.ENCRYPT_MODE, SecretKeySpec(keyBytes, "DES"))
        return cipher.doFinal(data)
    }
}
