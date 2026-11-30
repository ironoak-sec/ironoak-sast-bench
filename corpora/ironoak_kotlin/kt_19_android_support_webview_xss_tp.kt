package com.acme.support

import android.content.Intent
import android.webkit.WebView

class SupportPortalWebView {
    fun displayTicket(webView: WebView, intent: Intent) {
        val body = intent.getStringExtra("ticket_body") ?: ""
        webView.settings.javaScriptEnabled = true
        webView.loadData("<html><body><div class='msg'>$body</div></body></html>", "text/html", "UTF-8")
    }
}
