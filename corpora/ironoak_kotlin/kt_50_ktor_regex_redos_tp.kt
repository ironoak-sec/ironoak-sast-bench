package com.acme.validation

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.couponValidateRoute() {
    val evilRegex = Regex("^([a-zA-Z0-9]+)+$")
    get("/coupons/check") {
        val code = call.request.queryParameters["code"] ?: ""
        call.respondText(evilRegex.matches(code).toString())
    }
}
