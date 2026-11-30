package com.acme.download

import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class ExportHeaderSafeController {
    private val validLangs = setOf("en-US", "fr-FR", "de-DE", "es-ES")

    @GetMapping("/export/csv")
    fun download(@RequestParam lang: String, resp: HttpServletResponse): String {
        val safeLang = if (lang in validLangs) lang else "en-US"
        resp.setHeader("Content-Language", safeLang)
        resp.setHeader("X-Report-Tag", "export-$safeLang")
        return "id,amount\n1,42\n"
    }
}
