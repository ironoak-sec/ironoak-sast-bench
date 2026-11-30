package com.acme.sso

import org.springframework.stereotype.Controller
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam

@Controller
class SsoReturnController {
    @GetMapping("/sso/complete")
    fun completeLogin(@RequestParam returnTo: String): String {
        return "redirect:$returnTo"
    }
}
