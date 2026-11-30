package com.acme.support

import android.content.Intent
import android.text.TextUtils
import android.webkit.WebView

class SupportPortalSafeWebView {
    fun displayTicket(webView: WebView, intent: Intent) {
        val body = TextUtils.htmlEncode(intent.getStringExtra("ticket_body") ?: "")
        webView.settings.javaScriptEnabled = false
        webView.settings.allowFileAccess = false
        webView.loadData("<html><body><div class='msg'>$body</div></body></html>", "text/html", "UTF-8")
    }
}
