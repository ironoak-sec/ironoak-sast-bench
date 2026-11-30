package com.acme.billing

import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

interface InvoiceStore {
    fun loadById(id: Long): Pair<Long, String>?
}

fun Route.invoiceFetchRoute(store: InvoiceStore) {
    get("/invoices/{id}") {
        val invoiceId = call.parameters["id"]?.toLong() ?: 0L
        val record = store.loadById(invoiceId)
        call.respondText(record?.second ?: "not found")
    }
}
