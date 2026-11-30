package com.acme.sso

import org.springframework.stereotype.Controller
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam

@Controller
class SsoReturnSafeController {
    private val allowedTargets = mapOf(
        "home" to "/app/home",
        "billing" to "/app/billing",
        "settings" to "/app/settings"
    )

    @GetMapping("/sso/complete")
    fun completeLogin(@RequestParam targetKey: String): String {
        val destination = allowedTargets[targetKey] ?: "/app/home"
        return "redirect:$destination"
    }
}
