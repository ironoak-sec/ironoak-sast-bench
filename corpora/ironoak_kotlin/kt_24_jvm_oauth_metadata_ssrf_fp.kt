package com.acme.sso

import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

class OAuthMetadataSafeFetcher {
    private val http = HttpClient.newHttpClient()
    private val trustedIssuers = mapOf(
        "google" to "https://accounts.google.com/.well-known/openid-configuration",
        "okta" to "https://acme.okta.com/.well-known/openid-configuration"
    )

    fun fetchDiscovery(providerKey: String): String {
        val endpoint = trustedIssuers[providerKey] ?: error("Unknown OIDC provider")
        val req = HttpRequest.newBuilder(URI.create(endpoint)).GET().build()
        return http.send(req, HttpResponse.BodyHandlers.ofString()).body()
    }
}
