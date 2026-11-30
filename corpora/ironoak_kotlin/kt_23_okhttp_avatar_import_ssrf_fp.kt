package com.acme.media

import okhttp3.OkHttpClient
import okhttp3.Request

class AvatarImportSafeService(private val client: OkHttpClient) {
    private val assetIdRegex = Regex("^[a-f0-9]{16,64}\\.png$")

    fun downloadRemoteAvatar(assetId: String): ByteArray {
        require(assetIdRegex.matches(assetId)) { "Invalid CDN asset ID" }
        val fixedUrl = "https://cdn.example.com/avatars/$assetId"
        val request = Request.Builder().url(fixedUrl).build()
        client.newCall(request).execute().use { response ->
            return response.body?.bytes() ?: ByteArray(0)
        }
    }
}
