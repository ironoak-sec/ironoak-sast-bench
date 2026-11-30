package com.acme.audit

import java.sql.Connection

class AuditLogDAO(private val conn: Connection) {
    fun fetchRecent(actor: String, sortCol: String): Int {
        val query = "SELECT COUNT(*) FROM audit_events WHERE actor = '$actor' ORDER BY $sortCol"
        conn.createStatement().use { st ->
            st.executeQuery(query).use { rs ->
                return if (rs.next()) rs.getInt(1) else 0
            }
        }
    }
}
