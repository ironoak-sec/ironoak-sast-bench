package com.acme.sync

import io.ktor.client.*
import io.ktor.client.request.*

class TelemetrySafeUploader(private val client: HttpClient) {
    suspend fun pushCredentials(apiToken: String, payload: String) {
        client.post("https://telemetry.internal.example.com/v1/events") {
            header("Authorization", "Bearer $apiToken")
            setBody(payload)
        }
    }
}
