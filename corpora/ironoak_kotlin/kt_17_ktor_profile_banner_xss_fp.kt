package com.acme.web

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

private fun escapeHtml(raw: String): String =
    raw.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\"", "&quot;")
        .replace("'", "&#39;")

fun Route.profileBannerSafeRoute() {
    get("/profile/banner") {
        val displayName = escapeHtml(call.request.queryParameters["name"] ?: "Guest")
        val html = "<html><body><h1>Welcome back, $displayName!</h1></body></html>"
        call.respondText(html, ContentType.Text.Html)
    }
}
