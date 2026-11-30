package com.acme.audit

import java.sql.Connection

class AuditLogSafeDAO(private val conn: Connection) {
    private val allowedSortColumns = mapOf(
        "time" to "created_at",
        "event" to "event_type",
        "severity" to "severity_level"
    )

    fun fetchRecent(actor: String, sortKey: String): Int {
        val safeCol = allowedSortColumns[sortKey] ?: "created_at"
        val query = "SELECT COUNT(*) FROM audit_events WHERE actor = ? ORDER BY $safeCol"
        conn.prepareStatement(query).use { ps ->
            ps.setString(1, actor)
            ps.executeQuery().use { rs ->
                return if (rs.next()) rs.getInt(1) else 0
            }
        }
    }
}
