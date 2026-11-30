package com.acme.download

import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class ExportHeaderController {
    @GetMapping("/export/csv")
    fun download(@RequestParam lang: String, resp: HttpServletResponse): String {
        resp.setHeader("Content-Language", lang)
        resp.setHeader("X-Report-Tag", "export-$lang")
        return "id,amount\n1,42\n"
    }
}
