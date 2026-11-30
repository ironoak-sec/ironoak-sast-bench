package com.acme.webhooks

import io.ktor.client.*
import io.ktor.client.request.*
import io.ktor.client.statement.*
import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.net.URI

fun Route.webhookDispatchSafeRoute(httpClient: HttpClient) {
    val allowedHosts = setOf("hooks.slack.com", "api.pagerduty.com")
    post("/webhooks/test") {
        val callbackUrl = call.request.queryParameters["url"] ?: ""
        val uri = URI(callbackUrl)
        if (uri.scheme != "https" || uri.host !in allowedHosts) {
            call.respond(HttpStatusCode.Forbidden, "disallowed webhook host")
            return@post
        }
        val resp = httpClient.get(uri.toString())
        call.respondText(resp.bodyAsText())
    }
}
