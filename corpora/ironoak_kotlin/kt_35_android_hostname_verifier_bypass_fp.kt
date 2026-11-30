package com.acme.net

import javax.net.ssl.HttpsURLConnection
import java.net.URL

class VerifiedHttpClient {
    fun openEndpoint(endpoint: URL): HttpsURLConnection {
        val conn = endpoint.openConnection() as HttpsURLConnection
        conn.hostnameVerifier = HttpsURLConnection.getDefaultHostnameVerifier()
        return conn
    }
}
