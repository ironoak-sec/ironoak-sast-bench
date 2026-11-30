package com.acme.jobs

import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.io.ByteArrayInputStream
import java.io.ObjectInputStream

fun Route.jobImportRoute() {
    post("/jobs/import") {
        val payload = call.receive<ByteArray>()
        val job = ObjectInputStream(ByteArrayInputStream(payload)).use { it.readObject() }
        call.respondText("queued: $job")
    }
}
