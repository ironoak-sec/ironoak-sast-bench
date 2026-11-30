package com.acme.orders

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.sql.Connection

fun Route.orderSearchSafeRoute(conn: Connection) {
    get("/orders/search") {
        val customerCode = call.request.queryParameters["customer"] ?: ""
        val sql = "SELECT order_id, total_cents FROM orders WHERE customer_code = ?"
        conn.prepareStatement(sql).use { ps ->
            ps.setString(1, customerCode)
            val rs = ps.executeQuery()
            val ids = mutableListOf<String>()
            while (rs.next()) {
                ids.add(rs.getString("order_id"))
            }
            call.respondText(ids.joinToString(","))
        }
    }
}
