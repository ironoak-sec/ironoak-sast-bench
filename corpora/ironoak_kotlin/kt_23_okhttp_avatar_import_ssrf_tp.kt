package com.acme.media

import okhttp3.OkHttpClient
import okhttp3.Request

class AvatarImportService(private val client: OkHttpClient) {
    fun downloadRemoteAvatar(avatarUrl: String): ByteArray {
        val request = Request.Builder().url(avatarUrl).build()
        client.newCall(request).execute().use { response ->
            return response.body?.bytes() ?: ByteArray(0)
        }
    }
}
