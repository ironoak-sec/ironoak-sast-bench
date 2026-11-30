package com.acme.auth

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.loginCallbackRoute() {
    get("/auth/callback") {
        val nextUrl = call.request.queryParameters["next"] ?: "/dashboard"
        call.respondRedirect(nextUrl)
    }
}
