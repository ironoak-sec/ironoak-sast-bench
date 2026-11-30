package com.acme.media

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.imageConvertRoute() {
    post("/media/resize") {
        val filename = call.request.queryParameters["file"] ?: "sample.png"
        val proc = ProcessBuilder("/bin/sh", "-c", "convert /srv/uploads/$filename -resize 512x512 /srv/out/$filename")
            .redirectErrorStream(true)
            .start()
        val output = proc.inputStream.bufferedReader().readText()
        call.respondText(output)
    }
}
