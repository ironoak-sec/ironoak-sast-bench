package com.acme.payments

class BillingApiSafeClient(private val secretProvider: (String) -> String) {
    fun authHeader(): String {
        val token = secretProvider("STRIPE_SECRET_KEY")
        return "Bearer $token"
    }
}
