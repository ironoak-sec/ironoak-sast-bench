package com.acme.mobile

import android.content.Context
import androidx.security.crypto.EncryptedFile
import androidx.security.crypto.MasterKey
import java.io.File

class OfflineTokenSafeCache(private val context: Context) {
    fun persistRefreshToken(refreshToken: String) {
        val masterKey = MasterKey.Builder(context)
            .setKeyScheme(MasterKey.KeyScheme.AES256_GCM)
            .build()
        val target = File(context.filesDir, "acme_refresh_token.enc")
        val encFile = EncryptedFile.Builder(
            context, target, masterKey, EncryptedFile.FileEncryptionScheme.AES256_GCM_HKDF_4KB
        ).build()
        encFile.openFileOutput().use { it.write(refreshToken.toByteArray()) }
    }
}
