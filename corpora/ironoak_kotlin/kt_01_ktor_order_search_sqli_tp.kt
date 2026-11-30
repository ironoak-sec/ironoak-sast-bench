package com.acme.orders

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.sql.Connection

fun Route.orderSearchRoute(conn: Connection) {
    get("/orders/search") {
        val customerCode = call.request.queryParameters["customer"] ?: ""
        val stmt = conn.createStatement()
        val sql = "SELECT order_id, total_cents FROM orders WHERE customer_code = '$customerCode'"
        val rs = stmt.executeQuery(sql)
        val ids = mutableListOf<String>()
        while (rs.next()) {
            ids.add(rs.getString("order_id"))
        }
        call.respondText(ids.joinToString(","))
    }
}
