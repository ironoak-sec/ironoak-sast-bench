package com.acme.mobile

import android.webkit.WebView

class BridgeWebViewConfigurator {
    fun configure(webView: WebView, bridge: Any) {
        webView.settings.javaScriptEnabled = true
        webView.settings.allowFileAccess = true
        webView.settings.allowUniversalAccessFromFileURLs = true
        webView.addJavascriptInterface(bridge, "NativeBridge")
    }
}
