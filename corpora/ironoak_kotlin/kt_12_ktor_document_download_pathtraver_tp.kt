package com.acme.docs

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.File

fun Route.documentDownloadRoute() {
    get("/docs/download") {
        val requested = call.request.queryParameters["name"] ?: ""
        val target = File("/srv/documents/$requested")
        call.respondBytes(target.readBytes())
    }
}
