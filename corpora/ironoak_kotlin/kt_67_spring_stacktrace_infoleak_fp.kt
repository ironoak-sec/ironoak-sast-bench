package com.acme.api

import org.slf4j.LoggerFactory
import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.ExceptionHandler
import org.springframework.web.bind.annotation.RestControllerAdvice

@RestControllerAdvice
class SafeErrorAdvice {
    private val log = LoggerFactory.getLogger(SafeErrorAdvice::class.java)

    @ExceptionHandler(Exception::class)
    fun handleAny(ex: Exception): ResponseEntity<Map<String, String>> {
        log.error("Unhandled request failure", ex)
        return ResponseEntity.internalServerError().body(mapOf("error" to "Internal server error"))
    }
}
