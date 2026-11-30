package com.acme.docs

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.File

fun Route.documentDownloadSafeRoute() {
    val baseDir = File("/srv/documents").canonicalFile
    get("/docs/download") {
        val requested = call.request.queryParameters["name"] ?: ""
        val candidate = File(baseDir, requested).canonicalFile
        if (!candidate.path.startsWith(baseDir.path + File.separator)) {
            call.respond(HttpStatusCode.Forbidden, "invalid path")
            return@get
        }
        call.respondBytes(candidate.readBytes())
    }
}
