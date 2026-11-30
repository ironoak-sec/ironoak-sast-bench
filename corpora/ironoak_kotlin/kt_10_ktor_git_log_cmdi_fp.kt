package com.acme.scm

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.gitChangelogSafeRoute() {
    val allowedBranches = setOf("main", "release", "staging")
    get("/scm/changelog") {
        val branch = call.request.queryParameters["branch"] ?: "main"
        if (branch !in allowedBranches) {
            call.respond(HttpStatusCode.Forbidden, "branch not allowed")
            return@get
        }
        val p = ProcessBuilder("git", "-C", "/srv/repo", "log", "-n", "20", branch).start()
        call.respondText(p.inputStream.bufferedReader().readText())
    }
}
