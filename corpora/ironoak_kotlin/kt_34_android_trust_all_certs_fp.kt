package com.acme.net

import java.security.KeyStore
import javax.net.ssl.SSLContext
import javax.net.ssl.TrustManagerFactory

class StrictTlsFactory {
    fun buildSslContext(): SSLContext {
        val tmf = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm())
        tmf.init(null as KeyStore?)
        return SSLContext.getInstance("TLSv1.3").apply {
            init(null, tmf.trustManagers, null)
        }
    }
}
