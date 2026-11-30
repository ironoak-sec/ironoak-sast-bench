package com.acme.session

import com.fasterxml.jackson.databind.ObjectMapper
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController

data class SessionState(val userId: String, val role: String)

@RestController
class SessionRestoreSafeController(private val mapper: ObjectMapper) {
    @PostMapping("/session/restore")
    fun restore(@RequestBody jsonBody: String): SessionState {
        return mapper.readValue(jsonBody, SessionState::class.java)
    }
}
