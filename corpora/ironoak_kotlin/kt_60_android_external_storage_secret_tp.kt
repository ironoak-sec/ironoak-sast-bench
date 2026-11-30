package com.acme.mobile

import android.os.Environment
import java.io.File

class OfflineTokenCache {
    fun persistRefreshToken(refreshToken: String) {
        val publicDir = Environment.getExternalStorageDirectory()
        File(publicDir, "acme_refresh_token.txt").writeText(refreshToken)
    }
}
