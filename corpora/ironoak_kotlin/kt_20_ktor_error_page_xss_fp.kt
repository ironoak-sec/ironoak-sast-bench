package com.acme.gateway

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.errorEchoSafeRoute() {
    val traceRegex = Regex("^[a-f0-9-]{8,36}$")
    get("/status/check") {
        val raw = call.request.headers["X-Trace-Id"] ?: "none"
        val safeId = if (traceRegex.matches(raw)) raw else "invalid"
        call.respondText("Trace lookup failed for $safeId", ContentType.Text.Plain)
    }
}
