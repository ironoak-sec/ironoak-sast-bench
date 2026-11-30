package com.acme.pricing

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class FormulaSafeController {
    @GetMapping("/pricing/eval")
    fun compute(@RequestParam op: String, @RequestParam a: Double, @RequestParam b: Double): Double {
        return when (op) {
            "add" -> a + b
            "mul" -> a * b
            "sub" -> a - b
            else -> throw IllegalArgumentException("Unsupported operation")
        }
    }
}
