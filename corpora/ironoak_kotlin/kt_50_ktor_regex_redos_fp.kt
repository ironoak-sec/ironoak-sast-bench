package com.acme.validation

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

fun Route.couponValidateSafeRoute() {
    val linearRegex = Regex("^[a-zA-Z0-9]{1,32}$")
    get("/coupons/check") {
        val code = call.request.queryParameters["code"] ?: ""
        call.respondText((code.length <= 32 && linearRegex.matches(code)).toString())
    }
}
