package com.acme.payments

class BillingApiClient {
    private val billingApiKey = "acme_live_billing_api_key_99887766554433221100"
    private val dbPassword = "ProdBillingPassword!2026"

    fun authHeader(): String = "Bearer $billingApiKey"
}
