package com.acme.sso

import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

class OAuthMetadataFetcher {
    private val http = HttpClient.newHttpClient()

    fun fetchDiscovery(issuerUrl: String): String {
        val req = HttpRequest.newBuilder(URI.create("$issuerUrl/.well-known/openid-configuration"))
            .GET()
            .build()
        return http.send(req, HttpResponse.BodyHandlers.ofString()).body()
    }
}
