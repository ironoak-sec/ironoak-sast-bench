package com.acme.api

import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.ExceptionHandler
import org.springframework.web.bind.annotation.RestControllerAdvice
import java.io.PrintWriter
import java.io.StringWriter

@RestControllerAdvice
class VerboseErrorAdvice {
    @ExceptionHandler(Exception::class)
    fun handleAny(ex: Exception): ResponseEntity<String> {
        val sw = StringWriter()
        ex.printStackTrace(PrintWriter(sw))
        return ResponseEntity.internalServerError().body(sw.toString())
    }
}
