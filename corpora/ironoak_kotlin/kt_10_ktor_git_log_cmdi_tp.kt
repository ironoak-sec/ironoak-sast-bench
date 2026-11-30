package com.acme.scm

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.gitChangelogRoute() {
    get("/scm/changelog") {
        val branch = call.request.queryParameters["branch"] ?: "main"
        val p = Runtime.getRuntime().exec(arrayOf("sh", "-c", "git -C /srv/repo log -n 20 $branch"))
        call.respondText(p.inputStream.bufferedReader().readText())
    }
}
