package com.acme.auth

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.loginCallbackSafeRoute() {
    get("/auth/callback") {
        val nextUrl = call.request.queryParameters["next"] ?: "/dashboard"
        val safePath = if (nextUrl.startsWith("/") && !nextUrl.startsWith("//")) nextUrl else "/dashboard"
        call.respondRedirect(safePath)
    }
}
