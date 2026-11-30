package com.acme.audit

import org.slf4j.LoggerFactory
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class AuthAuditController {
    private val log = LoggerFactory.getLogger(AuthAuditController::class.java)

    @PostMapping("/audit/note")
    fun addNote(@RequestParam userNote: String) {
        log.info("User submitted audit note: " + userNote)
    }
}
