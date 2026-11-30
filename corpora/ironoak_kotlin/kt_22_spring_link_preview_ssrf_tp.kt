package com.acme.preview

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.net.URL

@RestController
class LinkPreviewController {
    @GetMapping("/preview")
    fun fetchSnippet(@RequestParam target: String): String {
        val conn = URL(target).openConnection()
        return conn.getInputStream().bufferedReader().use { it.readText().take(500) }
    }
}
