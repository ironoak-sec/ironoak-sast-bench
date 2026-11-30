package com.acme.mobile

import android.webkit.WebView

class SafeWebViewConfigurator {
    fun configure(webView: WebView) {
        webView.settings.javaScriptEnabled = false
        webView.settings.allowFileAccess = false
        webView.settings.allowContentAccess = false
        webView.settings.allowUniversalAccessFromFileURLs = false
    }
}
