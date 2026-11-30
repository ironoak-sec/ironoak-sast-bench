package com.acme.billing

import org.jetbrains.exposed.sql.Table
import org.jetbrains.exposed.sql.select
import org.jetbrains.exposed.sql.transactions.transaction

object InvoicesTable : Table("invoices") {
    val id = long("id")
    val status = varchar("status", 32)
}

class InvoiceReportSafeService {
    fun listByStatus(statusFilter: String): List<Long> = transaction {
        InvoicesTable
            .select { InvoicesTable.status eq statusFilter }
            .map { it[InvoicesTable.id] }
    }
}
