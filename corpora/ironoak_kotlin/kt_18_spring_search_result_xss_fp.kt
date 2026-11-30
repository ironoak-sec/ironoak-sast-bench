package com.acme.search

import org.springframework.http.MediaType
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import org.springframework.web.util.HtmlUtils

@RestController
class SearchResultSafeController {
    @GetMapping("/search", produces = [MediaType.TEXT_HTML_VALUE])
    fun renderResults(@RequestParam q: String): String {
        val escaped = HtmlUtils.htmlEscape(q)
        return "<section><h2>Results for: $escaped</h2></section>"
    }
}
