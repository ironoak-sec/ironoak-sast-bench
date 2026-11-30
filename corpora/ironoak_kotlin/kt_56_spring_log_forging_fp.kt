package com.acme.audit

import org.slf4j.LoggerFactory
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class AuthAuditSafeController {
    private val log = LoggerFactory.getLogger(AuthAuditSafeController::class.java)

    @PostMapping("/audit/note")
    fun addNote(@RequestParam userNote: String) {
        val sanitized = userNote.replace(Regex("[\r\n\t]"), " ").take(200)
        log.info("User submitted audit note: {}", sanitized)
    }
}
