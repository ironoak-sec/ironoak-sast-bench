package com.acme.media

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

private val SAFE_IMAGE_NAME = Regex("^[A-Za-z0-9_-]{1,64}\\.(png|jpg)$")

fun Route.imageConvertSafeRoute() {
    post("/media/resize") {
        val filename = call.request.queryParameters["file"] ?: ""
        if (!SAFE_IMAGE_NAME.matches(filename)) {
            call.respond(HttpStatusCode.BadRequest, "invalid filename")
            return@post
        }
        val proc = ProcessBuilder("convert", "--", "/srv/uploads/$filename", "-resize", "512x512", "/srv/out/$filename")
            .redirectErrorStream(true)
            .start()
        val output = proc.inputStream.bufferedReader().readText()
        call.respondText(output)
    }
}
