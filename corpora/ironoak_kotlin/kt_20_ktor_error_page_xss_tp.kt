package com.acme.gateway

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.errorEchoRoute() {
    get("/status/check") {
        val traceId = call.request.headers["X-Trace-Id"] ?: "none"
        call.respondText("<p>Trace lookup failed for $traceId</p>", ContentType.Text.Html)
    }
}
