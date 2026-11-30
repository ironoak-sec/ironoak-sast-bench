package com.acme.search

import org.springframework.http.MediaType
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class SearchResultController {
    @GetMapping("/search", produces = [MediaType.TEXT_HTML_VALUE])
    fun renderResults(@RequestParam q: String): String {
        return "<section><h2>Results for: $q</h2></section>"
    }
}
