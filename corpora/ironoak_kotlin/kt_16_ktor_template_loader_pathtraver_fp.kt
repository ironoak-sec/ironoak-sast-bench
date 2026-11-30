package com.acme.ui

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.nio.file.Files
import java.nio.file.Paths

fun Route.themeLoaderSafeRoute() {
    val allowedThemes = mapOf(
        "light" to "light.css",
        "dark" to "dark.css",
        "high-contrast" to "hc.css"
    )
    get("/ui/theme") {
        val key = call.request.queryParameters["theme"] ?: "light"
        val fileName = allowedThemes[key] ?: "light.css"
        val content = Files.readString(Paths.get("/opt/themes", fileName))
        call.respondText(content)
    }
}
