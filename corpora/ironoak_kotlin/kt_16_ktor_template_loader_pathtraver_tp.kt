package com.acme.ui

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.nio.file.Files
import java.nio.file.Paths

fun Route.themeLoaderRoute() {
    get("/ui/theme") {
        val theme = call.request.queryParameters["theme"] ?: "default.css"
        val content = Files.readString(Paths.get("/opt/themes").resolve(theme))
        call.respondText(content)
    }
}
