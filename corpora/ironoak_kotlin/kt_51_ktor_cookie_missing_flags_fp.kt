package com.acme.auth

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.issueSessionCookieSafeRoute() {
    post("/session/start") {
        val token = call.request.headers["X-Internal-Token"] ?: "tok"
        call.response.cookies.append(
            Cookie(
                name = "SID",
                value = token,
                secure = true,
                httpOnly = true,
                extensions = mapOf("SameSite" to "Strict")
            )
        )
        call.respondText("ok")
    }
}
