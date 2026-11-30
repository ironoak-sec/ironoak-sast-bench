package com.acme.net

import javax.net.ssl.HostnameVerifier
import javax.net.ssl.HttpsURLConnection
import java.net.URL

class PermissiveHttpClient {
    fun openEndpoint(endpoint: URL): HttpsURLConnection {
        val conn = endpoint.openConnection() as HttpsURLConnection
        conn.hostnameVerifier = HostnameVerifier { _, _ -> true }
        return conn
    }
}
