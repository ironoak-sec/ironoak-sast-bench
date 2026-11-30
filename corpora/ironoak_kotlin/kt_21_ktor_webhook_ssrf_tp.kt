package com.acme.webhooks

import io.ktor.client.*
import io.ktor.client.request.*
import io.ktor.client.statement.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.webhookDispatchRoute(httpClient: HttpClient) {
    post("/webhooks/test") {
        val callbackUrl = call.request.queryParameters["url"] ?: ""
        val resp = httpClient.get(callbackUrl)
        call.respondText(resp.bodyAsText())
    }
}
