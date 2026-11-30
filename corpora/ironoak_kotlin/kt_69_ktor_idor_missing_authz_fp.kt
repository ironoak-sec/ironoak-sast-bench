package com.acme.billing

import io.ktor.http.*
import io.ktor.server.application.*
import io.ktor.server.response.*
import io.ktor.server.routing.*

interface ScopedInvoiceStore {
    fun loadForTenant(id: Long, tenantId: Long): String?
}

fun Route.invoiceFetchSafeRoute(store: ScopedInvoiceStore, currentTenant: (ApplicationCall) -> Long?) {
    get("/invoices/{id}") {
        val tenantId = currentTenant(call) ?: return@get call.respond(HttpStatusCode.Unauthorized)
        val invoiceId = call.parameters["id"]?.toLongOrNull() ?: return@get call.respond(HttpStatusCode.BadRequest)
        val payload = store.loadForTenant(invoiceId, tenantId)
            ?: return@get call.respond(HttpStatusCode.Forbidden)
        call.respondText(payload)
    }
}
