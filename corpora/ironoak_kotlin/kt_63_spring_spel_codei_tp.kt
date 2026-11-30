package com.acme.pricing

import org.springframework.expression.spel.standard.SpelExpressionParser
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class FormulaController {
    private val parser = SpelExpressionParser()

    @GetMapping("/pricing/eval")
    fun compute(@RequestParam expr: String): String {
        val result = parser.parseExpression(expr).value
        return result?.toString() ?: ""
    }
}
