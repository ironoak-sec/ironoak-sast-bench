package com.acme.sync

import io.ktor.client.*
import io.ktor.client.request.*

class TelemetryUploader(private val client: HttpClient) {
    suspend fun pushCredentials(apiToken: String, payload: String) {
        client.post("http://telemetry.internal.example.com/v1/events") {
            header("Authorization", "Bearer $apiToken")
            setBody(payload)
        }
    }
}
