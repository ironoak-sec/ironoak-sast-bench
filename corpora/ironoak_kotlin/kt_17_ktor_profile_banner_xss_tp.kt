package com.acme.web

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.profileBannerRoute() {
    get("/profile/banner") {
        val displayName = call.request.queryParameters["name"] ?: "Guest"
        val html = "<html><body><h1>Welcome back, $displayName!</h1></body></html>"
        call.respondText(html, ContentType.Text.Html)
    }
}
