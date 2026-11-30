package com.acme.preview

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.net.HttpURLConnection
import java.net.InetAddress
import java.net.URI

@RestController
class LinkPreviewSafeController {
    @GetMapping("/preview")
    fun fetchSnippet(@RequestParam target: String): String {
        val uri = URI(target)
        require(uri.scheme == "https") { "HTTPS required" }
        val addr = InetAddress.getByName(uri.host)
        require(!addr.isAnyLocalAddress && !addr.isLoopbackAddress && !addr.isSiteLocalAddress) {
            "Internal network address blocked"
        }
        val conn = uri.toURL().openConnection() as HttpURLConnection
        conn.instanceFollowRedirects = false
        return conn.inputStream.bufferedReader().use { it.readText().take(500) }
    }
}
