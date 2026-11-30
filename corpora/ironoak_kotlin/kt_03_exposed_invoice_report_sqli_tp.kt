package com.acme.billing

import org.jetbrains.exposed.sql.transactions.TransactionManager
import org.jetbrains.exposed.sql.transactions.transaction

class InvoiceReportService {
    fun listByStatus(statusFilter: String): List<Long> {
        val results = mutableListOf<Long>()
        transaction {
            val raw = "SELECT id FROM invoices WHERE status = '$statusFilter' ORDER BY created_at DESC"
            TransactionManager.current().exec(raw) { rs ->
                while (rs.next()) {
                    results.add(rs.getLong(1))
                }
            }
        }
        return results
    }
}
